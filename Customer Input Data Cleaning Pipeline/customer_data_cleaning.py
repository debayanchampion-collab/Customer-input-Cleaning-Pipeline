
"""
Customer Input Data Cleaning Pipeline
--------------------------------------
A modular Python application for cleaning customer comments.

Supported input formats:
    - CSV
    - XLSX

Required input column:
    - Comment

Usage:
    python customer_data_cleaning.py --input input.csv --output cleaned.csv
"""

import os
import re
import argparse
import pandas as pd
import emoji
import contractions

from bs4 import BeautifulSoup
from tqdm import tqdm


# ============================================
# CONFIGURATION
# ============================================

STOP_WORDS = set(['a', 'about', 'above', 'after', 'again', 'against', 'ain', 'all', 'am', 'an', 'and', 'any', 'are', 'aren', "aren't", 'as', 'at', 'be', 'because', 'been', 'before', 'being', 'below', 'between', 'both', 'but', 'by', 'can', 'couldn', "couldn't", 'd', 'did', 'didn', "didn't", 'do', 'does', 'doesn', "doesn't", 'doing', 'don', "don't", 'down', 'during', 'each', 'few', 'for', 'from', 'further', 'had', 'hadn', "hadn't", 'has', 'hasn', "hasn't", 'have', 'haven', "haven't", 'having', 'he', "he'd", "he'll", "he's", 'her', 'here', 'hers', 'herself', 'him', 'himself', 'his', 'how', 'i', "i'd", "i'll", "i'm", "i've", 'if', 'in', 'into', 'is', 'isn', "isn't", 'it', "it'd", "it'll", "it's", 'its', 'itself', 'just', 'll', 'm', 'ma', 'me', 'mightn', "mightn't", 'more', 'most', 'mustn', "mustn't", 'my', 'myself', 'needn', "needn't", 'now', 'o', 'of', 'off', 'on', 'once', 'only', 'or', 'other', 'our', 'ours', 'ourselves', 'out', 'over', 'own', 're', 's', 'same', 'shan', "shan't", 'she', "she'd", "she'll", "she's", 'should', "should've", 'shouldn', "shouldn't", 'so', 'some', 'such', 't', 'than', 'that', "that'll", 'the', 'their', 'theirs', 'them', 'themselves', 'then', 'there', 'these', 'they', "they'd", "they'll", "they're", "they've", 'this', 'those', 'through', 'to', 'too', 'under', 'until', 'up', 've', 'very', 'was', 'wasn', "wasn't", 'we', "we'd", "we'll", "we're", "we've", 'were', 'weren', "weren't", 'what', 'when', 'where', 'which', 'while', 'who', 'whom', 'why', 'will', 'with', 'won', "won't", 'wouldn', "wouldn't", 'y', 'you', "you'd", "you'll", "you're", "you've", 'your', 'yours', 'yourself', 'yourselves'])


# ============================================
# FUNCTION 1: HANDLE MISSING VALUES
# ============================================

def handle_missing_text(text):
    """Return an empty string when the input is missing."""
    if pd.isna(text):
        return ""
    return str(text)


# ============================================
# FUNCTION 2: REMOVE HTML
# ============================================

def remove_html(text):
    """Remove HTML tags and decode HTML entities."""
    text = BeautifulSoup(text, "html.parser").get_text(" ")
    return text


# ============================================
# FUNCTION 3: REMOVE EMOJIS
# ============================================

def remove_emojis(text):
    """Remove emojis from customer comments."""
    return emoji.replace_emoji(text, replace="")


# ============================================
# FUNCTION 4: REMOVE URLS
# ============================================

def remove_urls(text):
    """Remove HTTP, HTTPS and WWW links."""
    return re.sub(r"https?://\S+|www\.\S+", " ", text)


# ============================================
# FUNCTION 5: EXPAND CONTRACTIONS
# ============================================

def expand_contractions(text):
    """Expand English contractions such as don't and can't."""
    return contractions.fix(text)


# ============================================
# FUNCTION 6: NORMALIZE REPEATED CHARACTERS
# ============================================

def normalize_repeated_characters(text):
    """Reduce three or more repeated characters to two."""
    return re.sub(r"(.)\1{2,}", r"\1\1", text)


# ============================================
# FUNCTION 7: CONVERT TO LOWERCASE
# ============================================

def convert_lowercase(text):
    """Convert text to lowercase."""
    return text.lower()


# ============================================
# FUNCTION 8: REMOVE SPECIAL CHARACTERS
# ============================================

def remove_special_characters(text):
    """Keep English alphabetic characters and whitespace."""
    return re.sub(r"[^a-zA-Z\s]", " ", text)


# ============================================
# FUNCTION 9: NORMALIZE WHITESPACE
# ============================================

def normalize_whitespace(text):
    """Remove extra spaces and trim surrounding whitespace."""
    return re.sub(r"\s+", " ", text).strip()


# ============================================
# FUNCTION 10: REMOVE STOPWORDS
# ============================================

def remove_stopwords(text):
    """
    Remove configured English stopwords.
    Important negations are preserved in STOP_WORDS configuration.
    """
    words = text.split()
    cleaned_words = [
        word for word in words
        if word not in STOP_WORDS
    ]
    return " ".join(cleaned_words)


# ============================================
# FUNCTION 11: COMPLETE TEXT CLEANING PIPELINE
# ============================================

def clean_text(text):
    """
    Apply all text-cleaning operations in sequence.

    Processing order matches the main notebook.
    """
    text = handle_missing_text(text)

    if not text.strip():
        return ""

    text = remove_html(text)
    text = remove_emojis(text)
    text = remove_urls(text)
    text = expand_contractions(text)
    text = normalize_repeated_characters(text)
    text = convert_lowercase(text)
    text = remove_special_characters(text)
    text = normalize_whitespace(text)
    text = remove_stopwords(text)

    return normalize_whitespace(text)


# ============================================
# FUNCTION 12: LOAD INPUT FILE
# ============================================

def load_customer_data(input_file):
    """
    Load a CSV or XLSX file into a DataFrame.

    Raises:
        FileNotFoundError: If the input file does not exist.
        ValueError: If the extension is unsupported.
    """
    if not os.path.isfile(input_file):
        raise FileNotFoundError(
            f"Input file not found: {input_file}"
        )

    extension = os.path.splitext(input_file)[1].lower()

    if extension == ".csv":
        return pd.read_csv(input_file, encoding="utf-8-sig")

    if extension == ".xlsx":
        return pd.read_excel(input_file)

    raise ValueError(
        "Unsupported input format. Use CSV or XLSX."
    )


# ============================================
# FUNCTION 13: VALIDATE INPUT DATA
# ============================================

def validate_customer_data(df):
    """
    Validate the input DataFrame and identify the Comment column.

    Returns:
        The actual name of the Comment column.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input file contains no records.")

    comment_column = next(
        (
            column for column in df.columns
            if str(column).strip().lower() == "comment"
        ),
        None
    )

    if comment_column is None:
        raise ValueError(
            "Input file must contain a Comment column."
        )

    return comment_column


# ============================================
# FUNCTION 14: PROCESS CUSTOMER DATA
# ============================================

def process_customer_data(df, comment_column):
    """
    Clean customer comments and add processing information.

    Original comments are preserved.
    Missing and blank comments are marked as Skipped.
    Duplicate detection ignores blank comments.
    """
    result = df.copy()

    result["Original_Comment"] = result[comment_column]

    tqdm.pandas(desc="Cleaning customer comments")

    result["Cleaned_Comment"] = (
        result[comment_column].progress_apply(clean_text)
    )

    original_text = result["Original_Comment"]

    missing_or_blank = (
        original_text.isna()
        | original_text.astype(str).str.strip().eq("")
    )

    result["Input_Status"] = "Valid"
    result.loc[missing_or_blank, "Input_Status"] = "Missing or Blank"

    result["Cleaning_Status"] = "Success"
    result.loc[missing_or_blank, "Cleaning_Status"] = "Skipped"

    result["Error_Message"] = ""

    result["Word_Count_Before"] = (
        original_text.fillna("").astype(str)
        .str.split().str.len()
    )

    result["Word_Count_After"] = (
        result["Cleaned_Comment"].str.split().str.len()
    )

    normalized_original = (
        original_text.fillna("").astype(str)
        .str.strip().str.lower()
    )

    result["Is_Duplicate"] = (
        normalized_original.duplicated(keep="first")
        & ~missing_or_blank
    )

    return result


# ============================================
# FUNCTION 15: EXPORT CLEANED DATA
# ============================================

def export_customer_data(df, output_file):
    """
    Export the cleaned DataFrame to CSV or XLSX.
    Creates the output directory if necessary.
    """
    output_directory = os.path.dirname(
        os.path.abspath(output_file)
    )

    os.makedirs(output_directory, exist_ok=True)

    extension = os.path.splitext(output_file)[1].lower()

    if extension == ".csv":
        df.to_csv(
            output_file,
            index=False,
            encoding="utf-8-sig"
        )

    elif extension == ".xlsx":
        df.to_excel(output_file, index=False)

    else:
        raise ValueError(
            "Unsupported output format. Use CSV or XLSX."
        )

    return output_file


# ============================================
# FUNCTION 16: DISPLAY PROCESSING SUMMARY
# ============================================

def display_summary(df, output_file):
    """Display a summary of the completed cleaning process."""
    print("\n" + "=" * 55)
    print("CUSTOMER DATA CLEANING SUMMARY")
    print("=" * 55)

    print("Total records:", len(df))
    print(
        "Successful records:",
        (df["Cleaning_Status"] == "Success").sum()
    )
    print(
        "Skipped records:",
        (df["Cleaning_Status"] == "Skipped").sum()
    )
    print("Duplicate records:", df["Is_Duplicate"].sum())

    print(
        "Words before cleaning:",
        df["Word_Count_Before"].sum()
    )
    print(
        "Words after cleaning:",
        df["Word_Count_After"].sum()
    )

    print("Output file:", output_file)
    print("=" * 55)


# ============================================
# FUNCTION 17: MAIN FILE PROCESSING FUNCTION
# ============================================

def process_file(input_file, output_file):
    """
    Complete workflow: load, validate, clean and export data.
    """
    df = load_customer_data(input_file)

    comment_column = validate_customer_data(df)

    processed_df = process_customer_data(
        df,
        comment_column
    )

    export_customer_data(
        processed_df,
        output_file
    )

    display_summary(
        processed_df,
        output_file
    )

    return processed_df


# ============================================
# MAIN PROGRAM: COMMAND LINE INTERFACE
# ============================================

def main():
    """Read command-line arguments and run the pipeline."""
    parser = argparse.ArgumentParser(
        description="Customer Input Data Cleaning Pipeline"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the input CSV or XLSX file."
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Path for the cleaned CSV or XLSX file."
    )

    args = parser.parse_args()

    try:
        process_file(args.input, args.output)

    except Exception as error:
        parser.exit(
            status=1,
            message=f"\nERROR: {error}\n"
        )


if __name__ == "__main__":
    main()
