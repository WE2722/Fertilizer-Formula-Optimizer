# Fertilizer Formula Optimizer

## Overview
The Fertilizer Formula Optimizer is a user-friendly application that helps users find the most cost-effective blend of raw materials to meet specific NPK (Nitrogen, Phosphorus, Potassium) fertilizer requirements. The app uses mathematical optimization to suggest blends that meet or exceed user-defined minimum nutrient targets at the lowest possible cost.

## Features
- Add, edit, or delete raw materials and their NPK values/prices.
- Choose between three optimization modes:
  - **Optimal combination (overall cheapest):** Finds the single cheapest blend that meets or exceeds the NPK targets.
  - **All possible combinations:** Finds the cheapest blend for every valid subset of materials.
  - **Custom materials:** Allows the user to select which materials to include in the blend.
- Download results as Excel files.
- Simple, interactive interface.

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

1. Enter your desired minimum NPK values in the sidebar.
2. Select the optimization mode.
3. (Optional) Add or delete raw materials as needed.
4. (Optional) Edit material data directly in the table.
5. Click the appropriate button to start the optimization or view all combinations.
6. Review the suggested blend(s) and download results as Excel if desired.

## Troubleshooting

- If the app reports that `raw_materials.csv` is missing, create the file or add at least one material.
- Ensure all required Python packages are installed.
- For further help, contact the developer.

## Credits

Developed by Wiame el hafid & houssam rjili, July 2025.