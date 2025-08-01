
# Fertilizer Formula Optimizer v6.7

## Overview
Fertilizer Formula Optimizer is a bilingual (English/French) application that helps users find the most cost-effective blend of raw materials to meet custom fertilizer requirements, while respecting chemical compatibility rules. The app uses mathematical optimization to suggest blends that meet or exceed user-defined minimum nutrient targets at the lowest possible cost.

## Features
- Add, edit, or delete raw materials and their nutrient values/prices (N, P, K, secondary, and trace elements).
- Three optimization modes:
  - **Optimal combination (overall cheapest):** Finds the single cheapest blend that meets or exceeds all targets.
  - **All possible combinations:** Finds the cheapest blend for every valid, compatible subset of materials.
  - **Custom materials:** User selects which materials to include in the blend.
- Chemical compatibility rules: warns or blocks incompatible blends.
- Download results as Excel files.
- Fully translated interface (English/French). Switch language instantly.
- Modern, interactive UI with editable tables and filters.

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/WE2722/Fertilizer-Formula-Optimizer.git
   cd Fertilizer-Formula-Optimizer
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the application:**
   - Double-click `StartFertilizerApp.bat` **OR**
   - Run in terminal:
     ```bash
     streamlit run app.py
     ```

## Usage

1. Select your language (English or French) in the sidebar.
2. Enter your desired minimum NPK and (optionally) secondary/trace element values.
3. Select the optimization mode.
4. (Optional) Add or delete raw materials as needed.
5. (Optional) Edit material data directly in the table.
6. Click the appropriate button to start the optimization or view all combinations.
7. Review the suggested blend(s) and download results as Excel if desired.

## Troubleshooting

- If the app reports that `raw_materials.csv` is missing, create the file or add at least one material.
- Ensure all required Python packages are installed.
- For further help, contact the developer.

## Credits
Developed by Wiame el hafid & houssam rjili, July 2025.