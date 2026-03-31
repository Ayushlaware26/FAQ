import os
import csv
import pandas as pd


def ensure_output_dir(output_dir):
    """Creates the output directory if it doesn't exist."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📁 Created output folder: {output_dir}")


def save_to_csv(data, output_dir, filename):
    """Saves chat data to a CSV file."""
    ensure_output_dir(output_dir)
    filepath = os.path.join(output_dir, filename)

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Video URL", "Time", "Author", "Message", "Type", "Amount"])
        writer.writeheader()
        writer.writerows(data)

    print(f"💾 CSV saved to: {filepath}")


def save_to_excel(data, output_dir, filename):
    """Saves chat data to an Excel file."""
    ensure_output_dir(output_dir)
    filepath = os.path.join(output_dir, filename)

    df = pd.DataFrame(data)
    df.to_excel(filepath, index=False)

    print(f"💾 Excel saved to: {filepath}")


def save(data, output_dir, csv_filename, excel_filename, format="both"):
    """
    Save chat data based on selected format.
    format options: 'csv', 'excel', 'both'
    """
    if not data:
        print("⚠️  No data to save.")
        return

    if format == "csv":
        save_to_csv(data, output_dir, csv_filename)

    elif format == "excel":
        save_to_excel(data, output_dir, excel_filename)

    elif format == "both":
        save_to_csv(data, output_dir, csv_filename)
        save_to_excel(data, output_dir, excel_filename)

    else:
        print(f"❌ Unknown format: {format}. Use 'csv', 'excel', or 'both'.")