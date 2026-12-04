# TP1 - Answers

Name: Jana AL Jamal
M2 SID - Processus Data

Github repository:
https://github.com/janajamalll/energy-pipeline


# TP1
## Partie 1 
# 1,3 
The relationship is U-shaped. Electricity consumption is higher when it is very cold or very hot and lower when temperatures are moderate, probably because of heating and air conditioning.

The shape of the plots stays the same, but the consumption values become much smaller because they are divided by 1000 every time the cell is executed.

### Question 1

- The file paths are specific to the author's computer
- Some imported libraries are not installed
- The notebook depends on the order in which cells are executed
- Running the same cell twice can change the results.
- The code is not organized into functions
- There are no automatic tests to check the results
- Some values and settings are directly written in the code

### Q2
If the author had sent me only the notebook, i wouldn't know which libraries and versions to install and the notebook would fail because seaborn is missing, and i would have to install the missing libraries myself, which could cause version problems if the versions are not compatible.

### Q3
Using / is better because Windows and Linux use different separators, so we don't have to worry about that when running the code on another computer.

Also, path and data_dir are Path objects, not strings, so using + would give an error. Using path.parent also allows us to get the folder instead of the file itself.

### Q4
If we receive a value in real time and later receive a corrected value for the same timestamp, the notebook might keep the old one because it keeps the first row. The new function keeps the corrected one because it has a higher priority. So in this situation, the notebook would be wrong.

### Q5
It solves the problem we had in step 1 when running the same cell several times changed the results. By using a copy, we don't modify the original data, so we can run the function multiple times and still get the same result.

### Find out what validate="one_to_one" protects you from

It checks that each timestamp appears only once in both tables. If there are duplicates, it gives an error instead of creating extra rows when joining the tables.

Using local time could cause problems because some hours can be missing or repeated when the clocks change. For example, two different measurements could have the same timestamp and our function could remove one of them thinking it's a duplicate. This could also affect the hourly averages and the join with the weather data. Using UTC avoids these problems because there is no change between summer and winter time.