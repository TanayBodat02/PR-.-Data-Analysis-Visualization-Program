import pandas as pd
import matplotlib.pyplot as plt
import os

df = None


def load_dataset():
    global df

    print("\n== Load Dataset ==")
    path = input("Enter the path of the dataset (CSV file): ")

    try:
        df = pd.read_csv(path)
        print("Dataset loaded successfully!")
    except FileNotFoundError:
        print("Error: File not found!")
    except Exception as e:
        print("Error loading dataset:", e)


def explore_data():

    if df is None:
        print("Please load a dataset first!")
        return

    print("\n== Explore Data ==")
    print("1. Display the first 5 rows")
    print("2. Display the last 5 rows")
    print("3. Display column names")
    print("4. Display data types")
    print("5. Display basic info")

    choice = input("Enter your choice: ")

    if choice == '1':
        print(df.head())

    elif choice == '2':
        print(df.tail())

    elif choice == '3':
        print(df.columns.tolist())

    elif choice == '4':
        print(df.dtypes)

    elif choice == '5':
        df.info()

    else:
        print("Invalid choice!")


def dataframe_operations():

    global df

    if df is None:
        print("Please load a dataset first!")
        return

    print("\n== DataFrame Operations ==")
    print("1. Display shape of dataset")
    print("2. Display column names")
    print("3. Select a column")
    print("4. Filter rows")
    print("5. Sort data")
    print("6. Add a new column")

    choice = input("Enter your choice: ")

    if choice == '1':
        print("Dataset shape:", df.shape)

    elif choice == '2':
        print(df.columns.tolist())

    elif choice == '3':
        col = input("Enter column name: ")
        if col in df.columns:
            print(df[col])
        else:
            print("Column not found!")

    elif choice == '4':
        col = input("Enter column name: ")

        if col in df.columns:
            value = input("Enter value to filter: ")
            result = df[df[col].astype(str) == value]
            print(result)
        else:
            print("Column not found!")

    elif choice == '5':
        col = input("Enter column name: ")

        if col in df.columns:
            df = df.sort_values(by=col)
            print(df)
        else:
            print("Column not found!")

    elif choice == '6':
        col = input("Enter new column name: ")
        value = input("Enter value for the new column: ")
        df[col] = value
        print("New column added successfully!")
        print(df)

    else:
        print("Invalid choice!")


def handle_missing_data():

    global df

    if df is None:
        print("Please load a dataset first!")
        return

    print("\n== Handle Missing Data ==")
    print("1. Display rows with missing values")
    print("2. Fill missing values with mean")
    print("3. Drop rows with missing values")
    print("4. Replace missing values with a specific value")

    choice = input("Enter your choice: ")

    if choice == '1':
        missing = df[df.isnull().any(axis=1)]

        if missing.empty:
            print("No missing values found in the dataset!")
        else:
            print(missing)

    elif choice == '2':
        numeric_cols = df.select_dtypes(include='number').columns

        for col in numeric_cols:
            df[col] = df[col].fillna(df[col].mean())

        print("Missing values filled with mean successfully!")

    elif choice == '3':
        df.dropna(inplace=True)
        print("Rows with missing values dropped successfully!")

    elif choice == '4':
        value = input("Enter the value to replace missing values: ")
        df.fillna(value, inplace=True)
        print("Missing values replaced successfully!")

    else:
        print("Invalid choice!")


def descriptive_statistics():

    if df is None:
        print("Please load a dataset first!")
        return

    print("\n== Generate Descriptive Statistics ==")
    print("1. Display all descriptive statistics")
    print("2. Display mean")
    print("3. Display median")
    print("4. Display mode")
    print("5. Display minimum and maximum")

    choice = input("Enter your choice: ")

    numeric = df.select_dtypes(include='number')

    if choice == '1':
        print(df.describe())

    elif choice == '2':
        print(numeric.mean())

    elif choice == '3':
        print(numeric.median())

    elif choice == '4':
        print(df.mode().iloc[0])

    elif choice == '5':
        print("Minimum:\n", numeric.min())
        print("Maximum:\n", numeric.max())

    else:
        print("Invalid choice!")



def data_visualization():

    if df is None:
        print("Please load a dataset first!")
        return

    print("\n== Data Visualization ==")
    print("1. Bar Plot")
    print("2. Line Plot")
    print("3. Scatter Plot")
    print("4. Pie Chart")
    print("5. Histogram")
    print("6. Stack Plot")

    choice = input("Enter your choice: ")

    try:

        if choice == '1':
            print("== Bar Plot ==")
            x = input("Enter x-axis column name: ")
            y = input("Enter y-axis column name: ")

            df.plot(x=x, y=y, kind='bar')
            plt.title("Bar Plot")
            plt.xlabel(x)
            plt.ylabel(y)

        elif choice == '2':
            print("== Line Plot ==")
            x = input("Enter x-axis column name: ")
            y = input("Enter y-axis column name: ")

            df.plot(x=x, y=y, kind='line', marker='o')
            plt.title("Line Plot")
            plt.xlabel(x)
            plt.ylabel(y)

        elif choice == '3':
            print("== Scatter Plot ==")
            x = input("Enter x-axis column name: ")
            y = input("Enter y-axis column name: ")

            df.plot(x=x, y=y, kind='scatter')
            plt.title("Scatter Plot")
            plt.xlabel(x)
            plt.ylabel(y)

        elif choice == '4':
            print("== Pie Chart ==")
            col = input("Enter column name for pie chart: ")

            data = df[col].value_counts()

            data.plot(kind='pie', autopct='%1.1f%%')
            plt.title("Pie Chart")
            plt.ylabel("")

        elif choice == '5':
            print("== Histogram ==")
            col = input("Enter column name: ")

            df[col].plot(kind='hist', bins=10)
            plt.title("Histogram")
            plt.xlabel(col)

        elif choice == '6':
            print("== Stack Plot ==")
            cols = input(
                "Enter column names separated by commas: "
            ).split(',')

            cols = [c.strip() for c in cols]

            df[cols].plot(
                kind='area',
                stacked=True
            )

            plt.title("Stack Plot")
            plt.xlabel("Index")
            plt.ylabel("Values")

        else:
            print("Invalid choice!")
            return

        plt.tight_layout()
        plt.show()

        print("Visualization displayed successfully!")

    except KeyError:
        print("Invalid column name!")

    except Exception as e:
        print("Error generating visualization:", e)



def save_visualization():

    print("\n== Save Visualization ==")

    filename = input(
        "Enter file name to save the plot (e.g., scatter_plot.png): "
    )

    if not filename.lower().endswith('.png'):
        filename += '.png'

    if plt.get_fignums():
        plt.savefig(filename)
        print("Visualization saved as", filename, "successfully!")
    else:
        print("No visualization available to save!")


def main():

    while True:

        print("\n========== Data Analysis & Visualization Program ==========")

        print("Please select an option:")
        print("1. Load Dataset")
        print("2. Explore Data")
        print("3. Perform DataFrame Operations")
        print("4. Handle Missing Data")
        print("5. Generate Descriptive Statistics")
        print("6. Data Visualization")
        print("7. Save Visualization")
        print("8. Exit")

        print("===========================================================")

        choice = input("Enter your choice: ")

        if choice == '1':
            load_dataset()

        elif choice == '2':
            explore_data()

        elif choice == '3':
            dataframe_operations()

        elif choice == '4':
            handle_missing_data()

        elif choice == '5':
            descriptive_statistics()

        elif choice == '6':
            data_visualization()

        elif choice == '7':
            save_visualization()

        elif choice == '8':
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run the program
if __name__ == "__main__":
    main()