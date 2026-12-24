# NumPy Analyzer

A beginner-friendly, menu-driven Python console application built to perform essential NumPy array operations, mathematical calculations, array manipulations, and statistical analysis.

## Features

1. **Create a NumPy Array**
   - Supports creating **1D**, **2D**, and **3D** arrays from user input.
   - Includes a sub-menu for **Indexing** (fetching specific elements) and **Slicing** (extracting sub-arrays using `start:end` ranges).
2. **Perform Mathematical Operations**
   - Performs element-wise **Addition**, **Subtraction**, **Multiplication**, and **Division** between the original array and a second same-sized array.
3. **Combine or Split Arrays**
   - **Combine:** Vertically stacks two arrays of the same shape using `np.vstack()`.
   - **Split:** Divides the array into multiple parts using `np.array_split()`.
4. **Search, Sort, or Filter Arrays**
   - **Search:** Finds exact index positions of a target value using `np.where()`.
   - **Sort:** Sorts array elements row-wise using `np.sort()`.
   - **Filter:** Extracts values greater than a user-defined threshold using boolean indexing.
5. **Compute Aggregates and Statistics**
   - Calculates **Sum**, **Mean**, **Median**, **Standard Deviation**, and **Variance** of the array.

## Prerequisites

- Python 3.x
- NumPy library

## How to Run

1. Clone or download this repository to your local machine.
2. Open the terminal in the project folder.
3. Run the Python script:
```bash
python project.08py.py
```

## Project Assumptions

- Users enter space-separated numeric values matching the exact required element count (e.g., `rows * columns` for a 2D array).
- For mathematical operations and vertical stacking, the second array must match the size and shape of the primary array.
- An array must be created (Option 1) before running options 2 through 5.

## AI Usage Disclosure

- **Approach:** The core structure, menu-driven flow, and majority of the code were written independently from scratch.
- **Role of AI:** AI assistance was used selectively as a learning aid—specifically to understand how to structure nested `while` loops for the menu system and to verify the syntax of specific NumPy functions (such as `.reshape()`, `np.vstack()`, `np.where()`, and `np.array_split()`). No full code blocks were blindly copied; all logic was reviewed, customized, and tested manually.
