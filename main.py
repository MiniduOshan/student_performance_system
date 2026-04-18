import pandas as pd
from src.config import INPUT_FILE
from src.analyzer import StudentPerformanceAnalyzer


def main():
    df = pd.read_csv(INPUT_FILE)

    analyzer = StudentPerformanceAnalyzer(df)
    cleaned_df = analyzer.process()

    print("\nCleaned Dataset:\n")
    print(cleaned_df)

    print("\nSubject Summary:\n")
    print(analyzer.subject_summary())

    print("\nTop Student:\n")
    print(analyzer.top_student())

    print("\nWeakest Student:\n")
    print(analyzer.weakest_student())


if __name__ == "__main__":
    main()