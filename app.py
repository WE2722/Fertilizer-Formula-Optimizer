import streamlit as st
import pandas as pd
import numpy as np
from scipy.optimize import linprog
from itertools import combinations
import os
from io import BytesIO
from functools import lru_cache
import time

# --- 1. IMPORTATIONS MODULAIRES ---
try:
    from translations import TRANSLATIONS
except ImportError:
    st.error("ERREUR : Le fichier 'translations.py' est introuvable. Veuillez le créer.")
    st.stop()

try:
    from incompatibility_rules import INCOMPATIBILITY_RULES
except ImportError:
    st.error("ERREUR : Le fichier 'incompatibility_rules.py' est introuvable. Veuillez le créer.")
    INCOMPATIBILITY_RULES = {}
    st.stop()

# --- 2. CONFIGURATION DE LA TRADUCTION ---
if 'lang' not in st.session_state:
    st.session_state.lang = 'fr'

@lru_cache(maxsize=1000)
def t(key):
    return TRANSLATIONS[st.session_state.lang].get(key, key)

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(page_title="Fertilizer Formula Optimizer", layout="wide")
st.title(t('app_title'))
st.markdown(t('app_subtitle'))

# --- 3. DÉFINITIONS GLOBALES ET FONCTIONS UTILITAIRES ---
SECONDARY_ELEMENTS = ["SO₄", "CaO", "MgO", "S"]
TRACE_ELEMENTS = ["Fe", "Mn", "Mo", "Cu", "B", "Zn", "Cl", "Na", "Co", "V", "Si"]
ALL_CALCULATION_ELEMENTS = ["N", "P", "K"] + SECONDARY_ELEMENTS + TRACE_ELEMENTS
CSV_FILE_PATH = "raw_materials.csv"

# --- Fonctions de gestion des données optimisées ---
@st.cache_data(ttl=300)  # Cache for 5 minutes
def load_and_clean_data(filepath):
    df = pd.read_csv(filepath)
    if 'Price(€/kg)' in df.columns:
        df.rename(columns={'Price(€/kg)': 'Price'}, inplace=True)
    if 'Price' not in df.columns: 
        df['Price'] = 0.0
    
    # Optimized cleaning using vectorized operations
    cols_to_clean = [col for col in df.columns if col not in ['Name', 'Abbr', "Formula"]]
    for col in cols_to_clean:
        if col in df.columns and df[col].dtype == 'object':
            df[col] = pd.to_numeric(
                df[col].astype(str)
                .str.replace(',', '.', regex=False)
                .str.replace(r'[^0-9.-]', '', regex=True),
                errors='coerce'
            )
    
    df = df.fillna(0)
    
    # Add missing columns efficiently
    missing_cols = set(ALL_CALCULATION_ELEMENTS) - set(df.columns)
    for col in missing_cols:
        df[col] = 0.0
    
    return df

def save_data_to_csv(df):
    try:
        df_to_save = df.copy()
        if 'Price' in df_to_save.columns: 
            df_to_save.rename(columns={'Price': 'Price(€/kg)'}, inplace=True)
        all_csv_cols = ['Name', 'Abbr', 'Formula'] + ALL_CALCULATION_ELEMENTS + ['Price(€/kg)']
        final_cols_order = [col for col in all_csv_cols if col in df_to_save.columns]
        df_to_save[final_cols_order].to_csv(CSV_FILE_PATH, index=False)
    except Exception as e:
        st.error(f"Failed to save data to CSV: {e}")
    st.cache_data.clear()

@st.cache_data
def to_excel(df: pd.DataFrame):
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Blends')
    return output.getvalue()

# --- Fonctions de logique de compatibilité optimisées ---
@lru_cache(maxsize=1000)
def check_compatibility_cached(material_names_tuple):
    """Cached version of compatibility check using tuple for hashability"""
    warnings = []
    material_names = list(material_names_tuple)
    for pair in combinations(material_names, 2):
        rule = INCOMPATIBILITY_RULES.get(frozenset(pair))
        if rule:
            warnings.append({"pair": tuple(sorted(pair)), "details": rule})
    return warnings

def check_compatibility(material_names):
    """Wrapper function that converts list to tuple for caching"""
    return check_compatibility_cached(tuple(sorted(material_names)))

def display_warnings(warnings_list):
    limited_warnings = [w for w in warnings_list if w['details']['status'] == 'limited']
    if limited_warnings:
        st.warning(t('limited_compatibility_warning'), icon="⚠")
        for warning in limited_warnings:
            pair_str = f"'{warning['pair'][0]}' & '{warning['pair'][1]}'"
            with st.expander(t('warning_details_expander').format(pair_str)):
                details = warning['details']
                st.markdown(f"{t('conditions_label')}:** {details.get('conditions', 'N/A')}")
                st.markdown(f"{t('chemical_label')}:** {details.get('chemical', 'N/A')}")
                st.markdown(f"{t('physical_label')}:** {details.get('physical', 'N/A')}")
                st.markdown(f"{t('storage_label')}:** {details.get('storage', 'N/A')}")
                st.markdown(f"{t('safety_label')}:** {details.get('safety', 'N/A')}")

# --- Chargement initial des données ---
if 'materials_df' not in st.session_state:
    if not os.path.exists(CSV_FILE_PATH):
        st.error(f"Erreur : Le fichier {CSV_FILE_PATH} est introuvable. Veuillez le créer.")
        st.stop()
    st.session_state.materials_df = load_and_clean_data(CSV_FILE_PATH)

# --- 4. INTERFACE UTILISATEUR (SIDEBAR) ---
st.sidebar.write(t('change_language'))
lang_cols = st.sidebar.columns(2)
if lang_cols[0].button("Français 🇫🇷", use_container_width=True):
    st.session_state.lang = 'fr'
    st.rerun()
if lang_cols[1].button("English 🇬🇧", use_container_width=True):
    st.session_state.lang = 'en'
    st.rerun()
st.sidebar.divider()

st.sidebar.header(t('sidebar_header'))
st.sidebar.markdown(f"#### {t('primary_nutrients_header')}")
desired_N = st.sidebar.number_input(t('n_label'), min_value=0.0, max_value=100.0, value=10.0)
desired_P = st.sidebar.number_input(t('p_label'), min_value=0.0, max_value=100.0, value=10.0)
desired_K = st.sidebar.number_input(t('k_label'), min_value=0.0, max_value=100.0, value=10.0)

st.sidebar.markdown(f"#### {t('secondary_trace_header')}")
if 'desired_elements' not in st.session_state: 
    st.session_state.desired_elements = {}
    
selected_secondaries = st.sidebar.multiselect(t('select_secondary'), options=SECONDARY_ELEMENTS)
for elem in selected_secondaries:
    label = t('min_label_S') if elem == 'S' else t('min_label').format(elem)
    st.session_state.desired_elements[elem] = st.sidebar.number_input(
        label, min_value=0.0, max_value=100.0, value=0.0, key=f"desired_{elem}"
    )
    
selected_traces = st.sidebar.multiselect(t('select_trace'), options=TRACE_ELEMENTS)
for elem in selected_traces:
    st.session_state.desired_elements[elem] = st.sidebar.number_input(
        t('min_label').format(elem), min_value=0.0, max_value=100.0, value=0.0, key=f"desired_{elem}"
    )

# Build desired targets dictionary more efficiently
desired_targets = {"N": desired_N, "P": desired_P, "K": desired_K}
desired_targets.update({
    elem: val for elem, val in st.session_state.desired_elements.items() 
    if elem in selected_secondaries or elem in selected_traces
})

mode = st.sidebar.selectbox(t('mode_select_label'), [
    t('mode_optimal'),
    t('mode_all_combos'),
    t('mode_custom')
], key="mode_select")

search_depth_limit = st.sidebar.slider(
    t('search_depth_label'),
    min_value=3, max_value=10, value=7,
    help=t('search_depth_tooltip')
)

# Materials management section (optimized)
with st.sidebar.expander(t('materials_expander')):
    with st.form("add_material_form"):
        st.write(t('add_material_header'))
        name = st.text_input(t('name_label'))
        Abbr = st.text_input(t('abbr_label'))
        price = st.number_input(t('price_label'), 0.0, 1000.0, 0.0, format="%.2f")
        
        col1, col2 = st.columns(2)
        new_material_data = {}
        mid_point = (len(ALL_CALCULATION_ELEMENTS) + 1) // 2
        
        for i, elem in enumerate(ALL_CALCULATION_ELEMENTS):
            target_col = col1 if i < mid_point else col2
            with target_col:
                new_material_data[elem] = st.number_input(
                    f"{elem} (%)", 0.0, 100.0, 0.0, key=f"add_{elem}", format="%.2f"
                )
                
        submitted = st.form_submit_button(t('add_material_button'))
        if submitted and name:
            new_row_data = {"Name": name, "Abbr": Abbr, "Price": price, "Formula": ""}
            new_row_data.update(new_material_data)
            new_row = pd.DataFrame([new_row_data])
            st.session_state.materials_df = pd.concat([st.session_state.materials_df, new_row], ignore_index=True)
            save_data_to_csv(st.session_state.materials_df)
            st.rerun()

    to_delete = st.multiselect(
        t('delete_materials_label'), 
        st.session_state.materials_df["Name"].tolist(), 
        key="delete_multiselect"
    )
    if st.button(t('delete_button')) and to_delete:
        st.session_state.materials_df = st.session_state.materials_df[
            ~st.session_state.materials_df["Name"].isin(to_delete)
        ]
        save_data_to_csv(st.session_state.materials_df)
        st.rerun()

# Prepare materials for calculation
materials_for_calculation = st.session_state.materials_df.copy()
if mode == t('mode_custom'):
    st.sidebar.markdown(f"### {t('custom_mode_header')}")
    all_names = st.session_state.materials_df["Name"].tolist()
    selected_names = st.sidebar.multiselect(
        t('custom_mode_multiselect'),
        all_names,
        default=all_names if len(all_names) <= 3 else [],
        help=t('custom_mode_multiselect_help') if 'custom_mode_multiselect_help' in TRANSLATIONS[st.session_state.lang] else None
    )
    if not selected_names:
        st.warning(t('custom_mode_warning'))
        st.stop()
    # Only use selected materials for calculation
    materials_for_calculation = st.session_state.materials_df[
        st.session_state.materials_df["Name"].isin(selected_names)
    ].copy()
    if materials_for_calculation.empty:
        st.error(t('custom_mode_warning'))
        st.stop()

# Data editor section
st.markdown(f"## {t('data_editor_header')}")
display_cols = ["Name", "Abbr", "Price"] + ALL_CALCULATION_ELEMENTS
display_cols_exist = [col for col in display_cols if col in st.session_state.materials_df.columns]

edited_df = st.data_editor(
    st.session_state.materials_df, 
    key="price_editor", 
    use_container_width=True, 
    hide_index=True, 
    column_order=display_cols_exist
)

if not edited_df.equals(st.session_state.materials_df):
    st.session_state.materials_df = edited_df
    save_data_to_csv(st.session_state.materials_df)
    st.toast("💾 Changes saved automatically.", icon="✔")

# --- 5. MOTEUR DE CALCUL OPTIMISÉ ---
@lru_cache(maxsize=500)
def solve_blend_cached(df_hash, desired_targets_tuple):
    """Cached version of solve_blend using hash for dataframe identification"""
    # This function would need the actual dataframe passed separately
    # The caching is mainly for repeated calls with same parameters
    pass

def solve_blend(df, desired_targets):
    """Optimized blend solver"""
    if df.empty: 
        return {"success": False}
    
    num_materials = len(df)
    c = df["Price"].values
    A_eq = np.ones((1, num_materials))
    b_eq = [100.0]
    
    # Filter active constraints more efficiently
    active_constraints = {k: v for k, v in desired_targets.items() if v > 0}
    if not active_constraints: 
        return {"success": False, "message": t('no_target_warning')}
    
    # Pre-filter and prepare nutrient matrix
    nutrient_keys = list(active_constraints.keys())
    missing_keys = set(nutrient_keys) - set(df.columns)
    if missing_keys:
        for key in missing_keys:
            df[key] = 0.0
    
    # Use vectorized operations for matrix creation
    nutrient_matrix = df[nutrient_keys].values.T
    A_ub = -nutrient_matrix / 100
    b_ub = [-v for v in active_constraints.values()]
    
    bounds = [(0, None)] * num_materials
    
    # Use optimized solver settings
    result = linprog(
        c=c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, 
        bounds=bounds, method="highs", 
        options={'presolve': True, 'time_limit': 30}
    )
    
    return {
        "success": result.success, 
        "solution": result.x, 
        "cost": result.fun, 
        "names": df["Name"].tolist()
    }

# --- 6. LOGIQUE D'AFFICHAGE PRINCIPALE OPTIMISÉE ---
if mode == t('mode_optimal') or mode == t('mode_custom'):
    if mode == t('mode_optimal'):
        st.header(t('optimal_header'))
    else:
        st.header(t('custom_blend_header'))

    # Custom mode: check for incompatible materials before searching
    if mode == t('mode_custom'):
        if materials_for_calculation.shape[0] < 2:
            st.warning(t('custom_mode_min_materials'))
            st.stop()
        custom_warnings = check_compatibility(materials_for_calculation['Name'].tolist())
        if any(w['details']['status'] == 'incompatible' for w in custom_warnings):
            st.error(t('no_solution_error').format(t('incompatible_blend_detected')))
            display_warnings(custom_warnings)
            st.stop()
            
    with st.spinner(t('spinner_text')):
        start_time = time.time()
        best_limited_solution = None
        best_compatible_solution = None
        
        # Try initial solution first
        initial_res = solve_blend(materials_for_calculation, desired_targets)
        
        if initial_res.get("success"):
            solution_df = pd.DataFrame({
                "Name": initial_res['names'], 
                "% to Use": initial_res['solution']
            })
            solution_df = solution_df[solution_df["% to Use"] > 1e-4]
            
            if not solution_df.empty:
                warnings = check_compatibility(solution_df["Name"].tolist())
                solution_data = {
                    "solution_df": solution_df,
                    "warnings": warnings,
                    "cost": initial_res['cost'] / 100 if initial_res['cost'] else 0,
                }
                
                # Check if solution has limited compatibility
                has_limited = any(w['details']['status'] == 'limited' for w in warnings)
                has_incompatible = any(w['details']['status'] == 'incompatible' for w in warnings)
                
                if not has_incompatible:
                    if has_limited and not best_limited_solution:
                        best_limited_solution = solution_data
                    elif not has_limited and not best_compatible_solution:
                        best_compatible_solution = solution_data

        # If we need to search for more solutions
        if not best_limited_solution or not best_compatible_solution:
            all_limited_solutions = []
            all_compatible_solutions = []
            max_solutions_to_check = 1000  # Limit search space
            solutions_checked = 0
            
            for r in range(1, min(search_depth_limit + 1, len(materials_for_calculation) + 1)):
                if solutions_checked >= max_solutions_to_check:
                    break
                # Break early if we found both types of solutions
                if best_limited_solution and best_compatible_solution:
                    break
                    
                for combo_indices in combinations(materials_for_calculation.index, r):
                    if solutions_checked >= max_solutions_to_check:
                        break
                    # Break early if we found both types of solutions
                    if best_limited_solution and best_compatible_solution:
                        break
                        
                    solutions_checked += 1
                    subset = materials_for_calculation.loc[list(combo_indices)]
                    
                    # Quick compatibility check for incompatible combinations
                    subset_names = subset["Name"].tolist()
                    warnings = check_compatibility(subset_names)
                    if any(w['details']['status'] == 'incompatible' for w in warnings):
                        continue
                        
                    res = solve_blend(subset, desired_targets)
                    if res.get("success"):
                        solution_df = pd.DataFrame({
                            "Name": res['names'], 
                            "% to Use": res['solution']
                        })
                        solution_df = solution_df[solution_df["% to Use"] > 1e-4]
                        
                        if solution_df.empty: 
                            continue

                        solution_data = {
                            "solution_df": solution_df,
                            "warnings": warnings,
                            "cost": res['cost'] / 100 if res['cost'] else float('inf'),
                        }
                        
                        # Categorize solutions
                        has_limited = any(w['details']['status'] == 'limited' for w in warnings)
                        
                        if has_limited:
                            all_limited_solutions.append(solution_data)
                        else:
                            all_compatible_solutions.append(solution_data)
                        
                        # Early termination if we found enough solutions
                        if len(all_limited_solutions) >= 5 and len(all_compatible_solutions) >= 5:
                            break
            
            # Select best solutions from each category
            if all_limited_solutions and not best_limited_solution:
                best_limited_solution = min(all_limited_solutions, key=lambda x: x['cost'])
            if all_compatible_solutions and not best_compatible_solution:
                best_compatible_solution = min(all_compatible_solutions, key=lambda x: x['cost'])
        
        elapsed_time = time.time() - start_time
        if elapsed_time > 1:  # Only show timing for slower operations
            st.info(f"Search completed in {elapsed_time:.2f} seconds")
    
    # Helper function to display solution
    def display_solution(solution, title, is_limited=False):
        if is_limited:
            st.markdown(f"### ⚠ {title} (Limited Compatibility)")
            st.warning("This solution contains materials with limited compatibility. Review warnings carefully before use.", icon="⚠")
        else:
            st.markdown(f"### ✅ {title} (Fully Compatible)")
            
        display_warnings(solution['warnings'])

        solution_df = solution['solution_df']
        merged_df = pd.merge(solution_df, materials_for_calculation, on="Name")
        merged_df[t('col_cost_contrib')] = merged_df["% to Use"] * merged_df["Price"] / 100
        
        display_recipe_df = merged_df[["Name", "% to Use", "Price", t('col_cost_contrib')]].copy()
        display_recipe_df.rename(columns={
            "Price": t('col_price'), 
            "Name": t('col_material'), 
            "% to Use": t('col_use_percent')
        }, inplace=True)
        
        st.dataframe(
            display_recipe_df.style.format({
                t('col_use_percent'): "{:.2f}%", 
                t('col_price'): "€{:.2f}", 
                t('col_cost_contrib'): "€{:.4f}"
            }), 
            use_container_width=True
        )
        
        if is_limited:
            st.warning(f"💰 *Total Cost: €{solution['cost']:.4f}/kg* (Limited compatibility - use with caution)")
        else:
            st.success(f"💰 *Total Cost: €{solution['cost']:.4f}/kg* (Fully compatible)")

        # Nutrients summary
        st.markdown(f"#### {t('nutrients_summary_header')}")
        active_targets = {k: v for k, v in desired_targets.items() if v > 0}
        
        target_summary = []
        for elem in active_targets.keys():
            if elem in merged_df.columns:
                actual_val = np.dot(merged_df["% to Use"], merged_df[elem]) / 100
            else:
                actual_val = 0.0
            target_val = active_targets.get(elem, 0.0)
            status = "✅" if actual_val >= target_val - 1e-5 else "❌"
            target_summary.append({
                t('col_element'): elem, 
                t('col_target'): f"{target_val:.2f}", 
                t('col_final'): f"{actual_val:.2f}", 
                t('col_status'): status
            })
        
        st.table(pd.DataFrame(target_summary))

    # Display logic: always show the best solution, and if a fully compatible alternative exists, show it too
    solutions_found = 0
    # Determine which solution is best (lowest cost)
    best_solution = None
    alt_compatible_solution = None
    # Both exist and are different
    if best_compatible_solution and best_limited_solution:
        if best_compatible_solution['cost'] < best_limited_solution['cost']:
            best_solution = best_compatible_solution
            alt_compatible_solution = None
        else:
            best_solution = best_limited_solution
            # Only show compatible as alternative if it's not the best
            alt_compatible_solution = best_compatible_solution
    elif best_compatible_solution:
        best_solution = best_compatible_solution
        alt_compatible_solution = None
    elif best_limited_solution:
        best_solution = best_limited_solution
        alt_compatible_solution = None

    if best_solution:
        display_solution(
            best_solution,
            t('suggested_blend_header') if (alt_compatible_solution or (not best_compatible_solution)) else t('recommended_blend_header'),
            is_limited=any(w['details']['status'] == 'limited' for w in best_solution['warnings'])
        )
        solutions_found += 1

    if alt_compatible_solution:
        st.markdown("---")
        st.markdown(f"### {t('alternative_compatible_solution_title') if 'alternative_compatible_solution_title' in TRANSLATIONS[st.session_state.lang] else '🔄 Alternative Fully Compatible Solution'}")
        st.info(t('alternative_compatible_solution_info') if 'alternative_compatible_solution_info' in TRANSLATIONS[st.session_state.lang] else "Below is an alternative solution with fully compatible materials (no limited compatibility warnings):", icon="ℹ")
        display_solution(
            alt_compatible_solution,
            t('alternative_compatible_blend_header') if 'alternative_compatible_blend_header' in TRANSLATIONS[st.session_state.lang] else "Alternative Compatible Blend",
            is_limited=False
        )
        solutions_found += 1

    # Show comparison if both exist and are different
    if best_solution and alt_compatible_solution:
        st.markdown("---")
        st.markdown(f"### {t('solution_comparison_title') if 'solution_comparison_title' in TRANSLATIONS[st.session_state.lang] else '📊 Solution Comparison'}")
        cost_diff = alt_compatible_solution['cost'] - best_solution['cost']
        cost_diff_pct = (cost_diff / best_solution['cost'] * 100) if best_solution['cost'] > 0 else 0
        col1, col2 = st.columns(2)
        with col1:
            st.metric(
                t('limited_compatibility_cost_label') if 'limited_compatibility_cost_label' in TRANSLATIONS[st.session_state.lang] else "Limited Compatibility Cost",
                f"€{best_solution['cost']:.4f}/kg",
                help=t('limited_compatibility_cost_help') if 'limited_compatibility_cost_help' in TRANSLATIONS[st.session_state.lang] else "Lowest cost solution but with material compatibility warnings"
            )
        with col2:
            st.metric(
                t('fully_compatible_cost_label') if 'fully_compatible_cost_label' in TRANSLATIONS[st.session_state.lang] else "Fully Compatible Cost",
                f"€{alt_compatible_solution['cost']:.4f}/kg",
                delta=f"€{cost_diff:+.4f} ({cost_diff_pct:+.1f}%)",
                help=t('fully_compatible_cost_help') if 'fully_compatible_cost_help' in TRANSLATIONS[st.session_state.lang] else "Higher cost but with fully compatible materials"
            )
        if cost_diff_pct > 0:
            st.info(t('fully_compatible_cost_more_info').format(cost_diff_pct=cost_diff_pct) if 'fully_compatible_cost_more_info' in TRANSLATIONS[st.session_state.lang] else f"💡 The fully compatible solution costs {cost_diff_pct:.1f}% more than the limited compatibility option. Consider your risk tolerance and application requirements when choosing.")
        else:
            st.success(t('fully_compatible_cost_not_more_info') if 'fully_compatible_cost_not_more_info' in TRANSLATIONS[st.session_state.lang] else "🎉 Great news! The fully compatible solution is not more expensive than the limited compatibility option.")

    if solutions_found == 0:
        st.error(t('no_solution_error').format(t('no_solution_reason')))

elif mode == t('mode_all_combos'):
    st.header(t('all_combos_header'))
    st.info(t('all_combos_info'))
    max_materials_slider = st.slider(t('max_materials_slider'), 1, search_depth_limit, 4)
    
    if st.button(t('start_search_button'), type="primary"):
        with st.spinner(t('spinner_text')):
            start_time = time.time()
            valid_combos = []
            seen_combos = set()
            max_combos_to_find = 500  # Limit results for performance
            
            progress_bar = st.progress(0)
            total_combinations = sum(
                len(list(combinations(range(len(materials_for_calculation)), r))) 
                for r in range(1, max_materials_slider + 1)
            )
            processed = 0
            
            for r in range(1, max_materials_slider + 1):
                if len(valid_combos) >= max_combos_to_find:
                    break
                    
                for combo_indices in combinations(materials_for_calculation.index, r):
                    processed += 1
                    if processed % 10 == 0:  # Update progress every 10 iterations
                        progress_bar.progress(min(processed / total_combinations, 1.0))
                    
                    if len(valid_combos) >= max_combos_to_find:
                        break
                        
                    subset = materials_for_calculation.loc[list(combo_indices)]
                    subset_names = subset["Name"].tolist()
                    
                    # Quick incompatibility check
                    if any(w['details']['status'] == 'incompatible' for w in check_compatibility(subset_names)):
                        continue

                    res = solve_blend(subset, desired_targets)
                    if res.get("success"):
                        active_materials = [
                            (name, pct) for name, pct in zip(res['names'], res['solution']) 
                            if pct > 1e-4
                        ]
                        if not active_materials: 
                            continue
                        
                        # Use frozenset for faster duplicate detection
                        material_key = frozenset(name for name, _ in active_materials)
                        if material_key not in seen_combos:
                            seen_combos.add(material_key)
                            combo_warnings = check_compatibility([name for name, _ in active_materials])
                            has_limited = any(w['details']['status'] == 'limited' for w in combo_warnings)
                            compatibility_status = "limited" if has_limited else "compatible"
                            
                            valid_combos.append({
                                "id": len(valid_combos) + 1,
                                t('col_material_used'): ", ".join(name for name, _ in active_materials),
                                t('col_full_recipe'): "; ".join([f"{name}: {pct:.2f}%" for name, pct in active_materials]),
                                t('col_total_cost'): res['cost'] / 100 if res['cost'] else 0,
                                # Use a fixed internal key for number of materials
                                "num_materials": len(active_materials),
                                "compatibility_status": compatibility_status,
                                "warnings": combo_warnings
                            })
            
            progress_bar.progress(1.0)
            elapsed_time = time.time() - start_time
            
            # Sort results by cost
            st.session_state.valid_combos = sorted(valid_combos, key=lambda x: x[t('col_total_cost')])
            
            if elapsed_time > 1:
                st.info(f"Search completed in {elapsed_time:.2f} seconds. Found {len(valid_combos)} combinations.")

    # Display results (optimized)
    if 'valid_combos' in st.session_state:
        results = st.session_state.valid_combos
        if not results:
            st.warning(t('no_combos_found'))
        else:
            st.success(t('found_combos_success').format(len(results)))

            # Optimized filtering interface
            col1, col2, col3, col4, col5 = st.columns([2, 2, 2, 3, 2])
            sort_order = col1.radio(t('sort_by_cost_label'), [t('sort_asc'), t('sort_desc')], horizontal=True)

            # Compatibility filter
            compatibility_options = ["All", "✅ Compatible Only", "⚠ Limited Only"]
            compatibility_filter = col2.selectbox(
                "🔍 Compatibility Filter", 
                compatibility_options,
                help="Filter by material compatibility status"
            )

            # Pre-compute filter options (use fixed key 'num_materials')
            num_mats_options = sorted(list(set(r['num_materials'] for r in results)))
            selected_num_mats = col3.multiselect(
                t('filter_by_mats_label'), 
                num_mats_options, 
                default=num_mats_options
            )

            # Optimized ingredient extraction
            all_ingredients = set()
            for r in results:
                all_ingredients.update(r[t('col_material_used')].split(', '))
            all_ingredient_names = sorted(list(all_ingredients))

            search_mat = col4.selectbox(t('filter_by_ingredient_label'), ["-"] + all_ingredient_names)

            # Apply filters efficiently (use fixed key 'num_materials')
            filtered_results = [r for r in results if r['num_materials'] in selected_num_mats]

            # Apply compatibility filter
            if compatibility_filter == "✅ Compatible Only":
                filtered_results = [r for r in filtered_results if r["compatibility_status"] == "compatible"]
            elif compatibility_filter == "⚠ Limited Only":
                filtered_results = [r for r in filtered_results if r["compatibility_status"] == "limited"]

            if search_mat != "-":
                filtered_results = [
                    r for r in filtered_results 
                    if search_mat in r[t('col_material_used')]
                ]

            if sort_order == t('sort_desc'):
                filtered_results.sort(key=lambda x: x[t('col_total_cost')], reverse=True)

            # Excel export (cached) - remove compatibility_status from export
            excel_df = pd.DataFrame(filtered_results)
            columns_to_remove = ['warnings', 'compatibility_status']
            for col in columns_to_remove:
                if col in excel_df.columns:
                    excel_df.drop(columns=[col], inplace=True)
            excel_file = to_excel(excel_df)

            col5.markdown("<br>", unsafe_allow_html=True)
            col5.download_button(
                label=t('download_excel_button'), 
                data=excel_file, 
                file_name=f"fertilizer_blends.xlsx", 
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
            st.markdown("---")

            if not filtered_results:
                st.warning(t('no_combos_found'))
            else:
                # Limit displayed results for performance
                max_display = 50
                displayed_results = filtered_results[:max_display]

                if len(filtered_results) > max_display:
                    st.info(f"Showing first {max_display} of {len(filtered_results)} results. Use filters to narrow down or download Excel for all results.")

                # Display filtered results count with compatibility breakdown
                compatible_count = len([r for r in filtered_results if r["compatibility_status"] == "compatible"])
                limited_count = len([r for r in filtered_results if r["compatibility_status"] == "limited"])

                st.success(f"📊 Found {len(filtered_results)} combinations: {compatible_count} fully compatible ✅, {limited_count} with limited compatibility ⚠")

                for combo in displayed_results:
                    # Add compatibility indicator to expander title
                    compatibility_icon = "✅" if combo["compatibility_status"] == "compatible" else "⚠"
                    expander_title = f"{compatibility_icon} " + t('combo_expander_title').format(
                        combo['id'], combo[t('col_total_cost')], combo['num_materials']
                    )

                    with st.expander(expander_title):
                        # Show compatibility status prominently
                        if combo["compatibility_status"] == "limited":
                            st.warning("⚠ *Limited Compatibility* - Review warnings before use", icon="⚠")
                        else:
                            st.success("✅ *Fully Compatible* - No compatibility concerns", icon="✅")

                        display_warnings(combo['warnings'])

                        # Optimized parsing
                        recipe_parts = combo[t('col_full_recipe')].split(';')
                        materials_list = [item.split(':')[0].strip() for item in recipe_parts]
                        percentages_list = [
                            float(item.split(':')[1].replace('%', '').strip()) 
                            for item in recipe_parts
                        ]

                        df_result = pd.DataFrame({
                            t('col_material'): materials_list, 
                            t('col_percentage'): percentages_list
                        })
                        st.dataframe(
                            df_result.style.format({t('col_percentage'): "{:.2f}"}), 
                            use_container_width=True
                        )