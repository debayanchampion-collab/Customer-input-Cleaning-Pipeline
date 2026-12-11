# Customer Input Data Cleaning Pipeline

## 1. Project Overview

This project builds a Python-based text cleaning pipeline
that transforms raw customer comments into clean,
analysis-ready text.

It supports CSV and Excel input files containing a
column named `Comment`.

## 2. Main Features

- HTML tag removal
- Emoji removal
- Contraction expansion
- Repeated-character normalization
- URL removal
- Lowercase conversion
- Special-character removal
- Stopword removal
- Negation preservation
- Word count before and after cleaning
- Duplicate comment identification
- CSV and Excel export

## 3. Project Structure

Customer_Input_Data_Cleaning_Pipeline/
|
|-- data/
|   |-- input/
|   |-- output/
|
|-- reports/
|-- documentation/
|-- logs/
|-- tests/
|
|-- customer_data_cleaning.py
|-- Final_Cleaned_Customer_Data.csv
|-- Final_Cleaned_Customer_Data.xlsx
|-- Before_After_Examples.xlsx
|-- Performance_Benchmark_Report.xlsx

## 4. Requirements

Python 3.10 or later is recommended.

Install dependencies:

pip install -r requirements.txt

## 5. How to Run

CSV input:

python customer_data_cleaning.py --input data/input/customer_comments.csv --output data/output/cleaned_comments.csv

Excel input:

python customer_data_cleaning.py --input data/input/customer_comments.xlsx --output data/output/cleaned_comments.xlsx

The input file must contain a column named `Comment`.

## 6. Performance Results

Measured in the Google Colab environment:

| Dataset | Processing Time |
|---------|-----------------|
| 1,000 records | 0.59 seconds |
| 10,000 records | 3.79 seconds |

Both tests passed the project requirement of processing
1,000 or more records in under 120 seconds.

Actual performance depends on the execution environment
and input data.

## 7. Validation and Testing

- 10,000-record processing run completed successfully.
- 14-record raw input test completed successfully.
- Notebook and standalone script matched on all
  14 raw test records.
- Eight automated unit tests passed.

## 8. Important Notes

The 10,000-record benchmark dataset and the separate
14-record raw sample are different test datasets.

Duplicate detection flags repeated original comments.
It does not delete duplicate records.

Stopword removal can remove context, so negation words
such as no, not, nor and never are preserved.

## 9. Deliverables

- Python cleaning script
- Google Colab notebook
- Cleaned CSV and Excel outputs
- Before-and-after examples
- Performance benchmark report
- Automated unit tests
- Project documentation