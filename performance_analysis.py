import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def run_performance_analysis():
    try:
        # Load student performance CSV file
        file_path = input(
            "Enter CSV file path (Example: student_performance.csv): "
        )

        df = pd.read_csv(file_path)

        print("\n--- Raw Data ---")
        print(df.head())

        # Statistical summary using Pandas
        print("\n--- Statistical Summary ---")
        print(df.describe())

        # Convert selected columns to NumPy array
        scores = df[["Math", "Science", "English"]].to_numpy()

        # NumPy calculations
        mean_scores = np.mean(scores, axis=0)
        median_scores = np.median(scores, axis=0)
        std_dev_scores = np.std(scores, axis=0)

        print("\n--- NumPy Analysis ---")
        print(f"Mean Scores: {mean_scores}")
        print(f"Median Scores: {median_scores}")
        print(f"Standard Deviation: {std_dev_scores}")

        # Top performers
        top_math = df.loc[df["Math"].idxmax(), "Name"]
        top_science = df.loc[df["Science"].idxmax(), "Name"]
        top_english = df.loc[df["English"].idxmax(), "Name"]

        print("\n--- Top Performers ---")
        print(f"Math: {top_math}")
        print(f"Science: {top_science}")
        print(f"English: {top_english}")

        # Average scores bar chart
        subjects = ["Math", "Science", "English"]

        plt.figure(figsize=(6, 4))
        plt.bar(subjects, mean_scores)
        plt.title("Average Scores per Subject")
        plt.xlabel("Subjects")
        plt.ylabel("Average Score")
        plt.show()

        # Student-wise performance comparison
        df.plot(x="Name", y=["Math", "Science", "English"], kind="bar")
        plt.title("Student Performance Comparison")
        plt.ylabel("Scores")
        plt.show()

    except FileNotFoundError:
        print("Error: CSV file not found. Please check the file path.")

    except KeyError:
        print("Error: CSV file must contain Name, Math, Science, and English columns.")

    except Exception as e:
        print(f"Unexpected Error: {e}")


if __name__ == "__main__":
    run_performance_analysis()
