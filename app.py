import streamlit as st
import pandas as pd
import numpy as np
from scipy.optimize import linprog
from itertools import combinations
import os
from io import BytesIO


# --- CONFIGURATION ---
st.set_page_config(page_title="Fertilizer Formula Optimizer", layout="wide")
st.title("⚙ Fertilizer Formula Optimizer v3.1")

st.markdown("""
This tool finds the most cost-effective blend to meet your fertilizer needs based on *pure mathematical optimization*.
The NPK targets are treated as *minimum guarantees*. The results are the mathematically cheapest solutions, which may sometimes appear counter-intuitive (e.g., diluting a potent ingredient with a cheap filler).
""")

# --- DATA MANAGEMENT FUNCTIONS ---
CSV_FILE_PATH = "raw_materials.csv"

def save_data_to_csv(df):
    try:
        df.to_csv(CSV_FILE_PATH, index=False)
        st.toast(f"💾 Changes saved to {CSV_FILE_PATH}", icon="✔")
    except Exception as e:
        st.error(f"Failed to save data to CSV: {e}")

if 'materials_df' not in st.session_state:
    if not os.path.exists(CSV_FILE_PATH):
        st.error(f"Error: {CSV_FILE_PATH} not found. Please create this file.")
        st.stop()
    st.session_state.materials_df = pd.read_csv(CSV_FILE_PATH)

# --- FUNCTION TO PREPARE EXCEL FILE ---
def to_excel(df: pd.DataFrame):
    """Converts a DataFrame to an in-memory Excel file."""
    output = BytesIO()
    # Use the ExcelWriter to write the DataFrame to the in-memory buffer
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Blends')
    # Get the bytes from the buffer to use in the download button
    processed_data = output.getvalue()
    return processed_data


# --- SIDEBAR: NPK INPUT AND CONTROLS ---
st.sidebar.header("🌱 Input Your Desired NPK Formula")
# Set default values to demonstrate the issue clearly
desired_N = st.sidebar.number_input("Minimum Nitrogen (N) %", min_value=0.0, max_value=100.0, value=0.0)
desired_P = st.sidebar.number_input("Minimum Phosphorus (P) %", min_value=0.0, max_value=100.0, value=46.0)
desired_K = st.sidebar.number_input("Minimum Potassium (K) %", min_value=0.0, max_value=100.0, value=0.0)

mode = st.sidebar.selectbox("Select Mode", [
    "Optimal combination (overall cheapest)",
    "All possible combinations (view cheapest for each)",
    "Custom materials (user selection)"
], key="mode_select")

# --- ADD/DELETE MATERIALS IN SIDEBAR ---
with st.sidebar.expander("➕ Add/Delete Raw Materials"):
    with st.form("add_material_form"):
        name = st.text_input("Name")
        Abbr = st.text_input("Abbreviation")
        Formula = st.text_input("Formula")
        N = st.number_input("N (%)", 0.0, 100.0, 0.0)
        P = st.number_input("P (%)", 0.0, 100.0, 0.0)
        K = st.number_input("K (%)", 0.0, 100.0, 0.0)
        price = st.number_input("Price (€/kg)", 0.0, 100.0, 0.0)
        submitted = st.form_submit_button("Add Material")
        if submitted and name:
            new_row = pd.DataFrame([{"Name": name, "Abbr": Abbr, "Formula": Formula, "N": N, "P": P, "K": K, "SO₄": 0, "MgO": 0, "CaO": 0, "Price": price}])
            st.session_state.materials_df = pd.concat([st.session_state.materials_df, new_row], ignore_index=True)
            save_data_to_csv(st.session_state.materials_df)
            st.rerun()

    to_delete = st.multiselect("Select materials to delete:", st.session_state.materials_df["Name"].tolist(), key="delete_multiselect")
    if st.button("Delete Selected") and to_delete:
        st.session_state.materials_df = st.session_state.materials_df[~st.session_state.materials_df["Name"].isin(to_delete)]
        save_data_to_csv(st.session_state.materials_df)
        st.rerun()

# --- CUSTOM MATERIAL SELECTION LOGIC ---
materials_for_calculation = st.session_state.materials_df.copy()
if mode == "Custom materials (user selection)":
    st.sidebar.markdown("### ✅ Choose Materials")
    selected_names = st.sidebar.multiselect("Check materials to use:", materials_for_calculation["Name"].tolist(), default=[])
    if not selected_names:
        st.warning("Please select at least one material for Custom mode.")
        st.stop()
    materials_for_calculation = materials_for_calculation[materials_for_calculation["Name"].isin(selected_names)]

# --- PRICE EDITOR ---
st.markdown("## ✏ Edit Material Data (Changes are saved automatically)")
edited_df = st.data_editor(st.session_state.materials_df, key="price_editor", use_container_width=True, disabled=[])
if not edited_df.equals(st.session_state.materials_df):
    st.session_state.materials_df = edited_df
    save_data_to_csv(st.session_state.materials_df)


# --- CORE SOLVER FUNCTION (PURE MATHEMATICAL OPTIMIZER) ---
def solve_blend(df, desired_N, desired_P, desired_K):
    """
    Finds the single cheapest blend using pure linear programming without heuristics.
    """
    if df.empty: return {"success": False}
    
    num_materials = len(df)
    
    # Objective is always to minimize cost
    c = df["Price"].values
    
    # --- CONSTRAINTS ---
    # Equality constraint: The sum of all percentages must equal 100
    A_eq = np.ones((1, num_materials))
    b_eq = [100.0]
    
    # Inequality constraints (Nutrient content >= Desired content)
    # Modelled as -Nutrient_content <= -Desired_content
    nutrient_matrix = df[["N", "P", "K"]].values.T
    A_ub = -nutrient_matrix/100
    b_ub = [-desired_N, -desired_P, -desired_K]
    
    # Bounds for each variable (percentage must be non-negative)
    bounds = [(0, None)] * num_materials

    result = linprog(c=c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")
    
    return {"success": result.success, "solution": result.x, "cost": result.fun, "names": df["Name"].tolist()}


# --- 'FIND ALL COMBINATIONS' MODE LOGIC ---
if mode == "All possible combinations (view cheapest for each)":
    st.header("🔄 All Possible Combinations")
    st.info("This mode finds the *cheapest possible recipe* for every valid subset of materials.")
    max_materials = st.slider("Max materials per combo:", 1, 8, 4)
    if st.button("🔍 Start Searching for All Valid Combinations", type="primary"):
        with st.spinner(f"⏳ Searching all combinations..."):
            valid_combos = []
            seen_combos = set()
            df = materials_for_calculation
            for r in range(1, max_materials + 1): # Must use at least 1 for this mode's logic
                for combo_indices in combinations(df.index, r):
                    subset = df.loc[list(combo_indices)]
                    res = solve_blend(subset, desired_N, desired_P, desired_K)
                    if res["success"]:
                        solution = res["solution"]
                        filtered_materials = [(name, pct) for name, pct in zip(subset["Name"], solution) if pct > 1e-4]
                        material_key = tuple(sorted([name for name, _ in filtered_materials]))
                        if material_key not in seen_combos and len(material_key) > 0:
                            seen_combos.add(material_key)
                            cost_per_kg = res["cost"] / 100
                            # Create user-friendly strings for the Excel export
                            materials_str = ", ".join([name for name, _ in filtered_materials])
                            recipe_str = "; ".join([f"{name}: {pct:.2f}%" for name, pct in filtered_materials])
                            
                            valid_combos.append({
                                "Combination ID": len(valid_combos) + 1,
                                "Materials Used": materials_str,
                                "Full Recipe": recipe_str, # A new field for the detailed recipe
                                "Total Cost (€/kg)": cost_per_kg,
                                "Number of Materials": len(filtered_materials)
                            })
            st.session_state.valid_combos = valid_combos
            
    # --- Replace with this block ---
    if 'valid_combos' in st.session_state:
        results = st.session_state.valid_combos
        if not results:
            st.warning("No valid combinations found.")
        else:
            st.success(f"Found {len(results)} unique, optimal combinations!")
            
            # --- Add a 4th column for the download button ---
            col1, col2, col3, col4 = st.columns([2, 2, 3, 2])
            
            # Filter controls (these are the same as before)
            sort_order = col1.radio("Sort by Cost", ["Ascending (Cheapest First)", "Descending"], horizontal=True)
            results = sorted(results, key=lambda x: x["Total Cost (€/kg)"], reverse=(sort_order == "Descending"))
            num_mats_options = sorted(list(set(r['Number of Materials'] for r in results)))
            selected_num_mats = col2.multiselect("Filter by # of Materials", num_mats_options, default=num_mats_options)
            results = [r for r in results if r['Number of Materials'] in selected_num_mats]
            all_ingredient_names = sorted(list(set(m for r in results for m in r['Materials Used'].split(', '))))
            search_mat = col3.selectbox("Filter by Ingredient", ["-"] + all_ingredient_names)
            if search_mat != "-":
                results = [r for r in results if search_mat in r['Materials Used']]

            # --- Logic to prepare and display the download button ---
            # 1. Convert the filtered list of dictionaries to a DataFrame
            excel_df = pd.DataFrame(results)
            # 2. Convert the DataFrame to an in-memory Excel file
            excel_file = to_excel(excel_df)
            
            # 3. Display the button in the 4th column
            col4.markdown("<br>", unsafe_allow_html=True) # Align button vertically
            col4.download_button(
                label="📥 Download as Excel",
                data=excel_file,
                file_name=f"fertilizer_blends_for_{desired_N}-{desired_P}-{desired_K}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

            st.markdown("---")
            # Display results (updated to use the new data structure)
            for combo in results:
                with st.expander(f"Combo #{combo['Combination ID']} | Cost: €{combo['Total Cost (€/kg)']:.3f}/kg | Materials: {combo['Number of Materials']}"):
                    # Parse the recipe string back for display inside the expander
                    materials_list = [item.split(':')[0].strip() for item in combo['Full Recipe'].split(';')]
                    percentages_list = [float(item.split(':')[1].replace('%', '').strip()) for item in combo['Full Recipe'].split(';')]
                    df_result = pd.DataFrame({"Material": materials_list, "Percentage (%)": percentages_list})
                    st.dataframe(df_result.style.format({"Percentage (%)": "{:.2f}"}), use_container_width=True)


# --- 'OPTIMAL' AND 'CUSTOM' MODE LOGIC ---
else:
    if mode == "Optimal combination (overall cheapest)": st.header("🏆 Optimal Combination (Overall Cheapest)")
    else: st.header("✅ Custom Materials Blend")
    
    result_dict = solve_blend(materials_for_calculation, desired_N, desired_P, desired_K)
    
    if result_dict["success"]:
        st.markdown("### ✅ Suggested Blend Recipe")
        temp_df = pd.DataFrame({"Name": result_dict["names"], "% to Use": result_dict["solution"]})
        solution_df = pd.merge(temp_df, materials_for_calculation, on="Name")
        solution_df = solution_df[solution_df["% to Use"] > 1e-4]
        
        final_N = np.dot(solution_df['% to Use'], solution_df['N']) / 100
        final_P = np.dot(solution_df['% to Use'], solution_df['P']) / 100
        final_K = np.dot(solution_df['% to Use'], solution_df['K']) / 100

        solution_df["Cost Contribution (€)"] = solution_df["% to Use"] * solution_df["Price"] / 100
        total_cost = solution_df["Cost Contribution (€)"].sum()
        
        st.dataframe(solution_df[["Name", "% to Use", "Price", "Cost Contribution (€)"]].style.format({"% to Use": "{:.2f}%", "Price": "€{:.2f}", "Cost Contribution (€)": "€{:.4f}"}), use_container_width=True)
        st.success(f"💰 *Total Estimated Cost: €{total_cost:.3f} per kg of final product*")
        st.info(f"Final blend NPK is *{final_N:.2f} - {final_P:.2f} - {final_K:.2f}, which meets or exceeds your minimum target of **{desired_N} - {desired_P} - {desired_K}*.")
    else:
        st.error("❌ *No valid solution found.*")

