from config import YOUTUBE_URLS, OUTPUT_DIR, CSV_FILENAME, EXCEL_FILENAME, SAVE_FORMAT
from extractor import extract_multiple
from saver import save


def main():
    print("=" * 50)
    print("   YouTube Live Chat Extractor")
    print("=" * 50)

    # Step 1: Extract chats from all URLs
    all_chat_data = extract_multiple(YOUTUBE_URLS)

    # Step 2: Save to file
    save(
        data           = all_chat_data,
        output_dir     = OUTPUT_DIR,
        csv_filename   = CSV_FILENAME,
        excel_filename = EXCEL_FILENAME,
        format         = SAVE_FORMAT
    )

    print("\n✅ Done! Check the output/ folder for your files.")
    print("=" * 50)


if __name__ == "__main__":
    main()

