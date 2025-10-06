This project is a simple Python-based UFC fight prediction model.
It compares two fighters using basic statistics such as:
- Wins, Losses, and Draws
- Significant Strikes Landed per Minute (SLpM)
- Strike Defense Percentage

Using these stats, the program estimates which fighter has the higher
chance of winning based on a weighted formula that considers:
    • Win Rate (60% weight)
    • Effective Striking Performance (40% weight)

The final output includes:
- A printed analytics report
- A bar chart showing each fighter’s winning likelihood
- A predicted winner based on the calculated probability

---------------------------------------
2. HOW TO RUN
---------------------------------------
1. Make sure you have the required Python libraries installed:
   - pandas
   - numpy
   - matplotlib

   You can install them using:
   pip install pandas numpy matplotlib

2. Run the script in any Python IDE or terminal:
   python ufc_fight_predictor.py

3. The program will:
   - Print the fighter statistics and analytics results in the console
   - Display a bar chart comparing both fighters' win probabilities

---------------------------------------
3. HOW IT WORKS
---------------------------------------
Step 1: Collects basic stats (using placeholder data for two fighters).
Step 2: Calculates win rate and adjusts striking output based on opponent defense.
Step 3: Combines results into a prediction score.
Step 4: Displays the result visually and prints a short report.

---------------------------------------
4. CUSTOMIZATION
---------------------------------------
To compare different fighters:
- Edit the names and stats inside the `get_fighter_stats()` function.
- You can add more fighters or modify their data to simulate real matchups.

Example:
    if fighter_name == "Jon Jones":
        return {'Name': 'Jon Jones', 'Wins': 27, 'Losses': 1, 'Draws': 0, 'SLpM': 4.3, 'Str_Def': 65}

---------------------------------------
5. NOTES
---------------------------------------
• The data used here is manually entered and not pulled from a live UFC API.
• The model is for educational/demo purposes only.
• It demonstrates basic data analysis, math modeling, and visualization in Python.

---------------------------------------
6. OUTPUT EXAMPLE
---------------------------------------
================ UFC FIGHT PREDICTION REPORT ================
     Name  Wins  Losses  Draws  Win_Rate  SLpM  Str_Def
 Fighter A    18       4      0     81.82   5.5       60
 Fighter B    14       2      0     87.50   3.1       68
-------------------------------------------------------------
Effective Strikes: Fighter A = 1.76, Fighter B = 1.24
Prediction Likelihood: Fighter A = 54.79%, Fighter B = 45.21%
-------------------------------------------------------------
✅ Predicted Winner: Fighter A
=============================================================
