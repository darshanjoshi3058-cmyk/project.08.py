import numpy as np

print("Welcome to the NumPy Analyzer!")
print("=" * 30)

arr = None

while True:
    print("\nChoose an option:")
    print("1. Create a Numpy Array")
    print("2. Perform Mathematical Operations")
    print("3. Combine or Split Arrays")
    print("4. Search, Sort, or Filter Arrays")
    print("5. Compute Aggregates and Statistics")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # --- OPTION 1: Create Array + Indexing & Slicing ---
    if choice == "1":
        print("\nSelect the type of array to create:")
        print("1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")
        arr_type = input("Enter your choice: ")

        if arr_type == "1":
            n = int(input("\nEnter the number of elements: "))
            nums = [
                int(x)
                for x in input(
                    f"Enter {n} elements for the array separated by space: "
                ).split()
            ]
            arr = np.array(nums)

        elif arr_type == "2":
            rows = int(input("\nEnter the number of rows: "))
            cols = int(input("Enter the number of columns: "))
            total = rows * cols
            nums = [
                int(x)
                for x in input(
                    f"Enter {total} elements for the array separated by space: "
                ).split()
            ]
            arr = np.array(nums).reshape(rows, cols)

        elif arr_type == "3":
            depth = int(input("\nEnter the depth: "))
            rows = int(input("Enter the number of rows: "))
            cols = int(input("Enter the number of columns: "))
            total = depth * rows * cols
            nums = [
                int(x)
                for x in input(
                    f"Enter {total} elements for the array separated by space: "
                ).split()
            ]
            arr = np.array(nums).reshape(depth, rows, cols)

        else:
            print("Invalid choice!")
            continue

        print("\nArray created successfully:")
        print(arr)

        # Indexing & Slicing Sub-menu
        while True:
            print("\nChoose an operation:")
            print("1. Indexing")
            print("2. Slicing")
            print("3. Go Back")
            sub_op = input("Enter your choice: ")

            if sub_op == "1":
                if arr.ndim == 1:
                    i = int(input("Enter index: "))
                    print("Element:", arr[i])
                elif arr.ndim == 2:
                    r = int(input("Enter row index: "))
                    c = int(input("Enter column index: "))
                    print("Element:", arr[r, c])
                else:
                    d = int(input("Enter depth index: "))
                    r = int(input("Enter row index: "))
                    c = int(input("Enter column index: "))
                    print("Element:", arr[d, r, c])

            elif sub_op == "2":
                if arr.ndim == 2:
                    r_range = input("\nEnter the row range (start:end): ")
                    c_range = input("Enter the column range (start:end): ")
                    r1, r2 = [int(x) for x in r_range.split(":")]
                    c1, c2 = [int(x) for x in c_range.split(":")]
                    print("\nSliced Array:")
                    print(arr[r1:r2, c1:c2])
                else:
                    s_range = input("\nEnter the range (start:end): ")
                    s1, s2 = [int(x) for x in s_range.split(":")]
                    print("\nSliced Array:")
                    print(arr[s1:s2])

            elif sub_op == "3":
                break
            else:
                print("Invalid choice!")

    # --- OPTION 2: Mathematical Operations ---
    elif choice == "2":
        if arr is None:
            print("\nPlease create an array first (Option 1)!")
        else:
            print("\nChoose a mathematical operation:")
            print("1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Division")
            op = input("Enter your choice: ")

            total = arr.size
            nums = [
                int(x)
                for x in input(
                    f"\nEnter the same-size array elements ({total} elements"
                    " separated by space): "
                ).split()
            ]
            second_arr = np.array(nums).reshape(arr.shape)

            print("\nOriginal Array:")
            print(arr)
            print("\nSecond Array:")
            print(second_arr)

            if op == "1":
                print("\nResult of Addition:")
                print(arr + second_arr)
            elif op == "2":
                print("\nResult of Subtraction:")
                print(arr - second_arr)
            elif op == "3":
                print("\nResult of Multiplication:")
                print(arr * second_arr)
            elif op == "4":
                print("\nResult of Division:")
                print(arr / second_arr)
            else:
                print("Invalid choice!")

    # --- OPTION 3: Combine or Split Arrays ---
    elif choice == "3":
        if arr is None:
            print("\nPlease create an array first (Option 1)!")
        else:
            print("\nChoose an option:")
            print("1. Combine Arrays")
            print("2. Split Array")
            op = input("Enter your choice: ")

            if op == "1":
                total = arr.size
                nums = [
                    int(x)
                    for x in input(
                        "\nEnter the elements of another array to combine"
                        f" ({total} elements separated by space): "
                    ).split()
                ]
                second_arr = np.array(nums).reshape(arr.shape)

                print("\nOriginal Array:")
                print(arr)
                print("\nSecond Array:")
                print(second_arr)
                print("\nCombined Array (Vertical Stack):")
                print(np.vstack((arr, second_arr)))

            elif op == "2":
                parts = int(input("\nEnter number of splits: "))
                print("\nOriginal Array:")
                print(arr)
                print("\nSplit Arrays:")
                for part in np.array_split(arr, parts):
                    print(part)
            else:
                print("Invalid choice!")

    # --- OPTION 4: Search, Sort, or Filter Arrays ---
    elif choice == "4":
        if arr is None:
            print("\nPlease create an array first (Option 1)!")
        else:
            print("\nChoose an option:")
            print("1. Search a value")
            print("2. Sort the array")
            print("3. Filter values")
            op = input("Enter your choice: ")

            if op == "1":
                val = int(input("\nEnter value to search: "))
                result = np.where(arr == val)
                print("\nOriginal Array:")
                print(arr)
                print(f"Value {val} found at indices:", result)

            elif op == "2":
                print("\nOriginal Array:")
                print(arr)
                print("\nSorted Array:")
                print(np.sort(arr))
                print("(Sorting applied row-wise.)")

            elif op == "3":
                limit = int(
                    input("\nEnter threshold value (show greater than): ")
                )
                print("\nOriginal Array:")
                print(arr)
                print(f"\nFiltered Values (> {limit}):")
                print(arr[arr > limit])
            else:
                print("Invalid choice!")

    # --- OPTION 5: Compute Aggregates and Statistics ---
    elif choice == "5":
        if arr is None:
            print("\nPlease create an array first (Option 1)!")
        else:
            print("\nChoose an aggregate/statistical operation:")
            print("1. Sum")
            print("2. Mean")
            print("3. Median")
            print("4. Standard Deviation")
            print("5. Variance")
            op = input("Enter your choice: ")

            print("\nOriginal Array:")
            print(arr)

            if op == "1":
                print("\nSum of Array:", np.sum(arr))
            elif op == "2":
                print("\nMean of Array:", np.mean(arr))
            elif op == "3":
                print("\nMedian of Array:", np.median(arr))
            elif op == "4":
                print("\nStandard Deviation of Array:", np.std(arr))
            elif op == "5":
                print("\nVariance of Array:", np.var(arr))
            else:
                print("Invalid choice!")

    # --- OPTION 6: Exit ---
    elif choice == "6":
        print("Thank you for using the NumPy Analyzer! Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
     
    

