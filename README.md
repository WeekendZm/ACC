# CSV Data Cleaning and Visualization Command\-Line Tool README

**Tool Introduction**: A simple command\-line data processing tool developed based on Python\. Relying on Pandas, NumPy, and Matplotlib libraries, it realizes one\-click CSV file reading, intelligent data cleaning, core indicator statistics, multi\-dimensional data visualization, and export of cleaned data. This program is still under development, so that some features don't behave properly.

# I\. Core Features

- **Intelligent Data Reading**: Automatically compatible with UTF\-8 and GBK encoded CSV files, and automatically verifies the validity of file paths to avoid encoding errors\.

- **Comprehensive Data Cleaning**: Supports duplicate removal, multi\-strategy missing value handling, intelligent outlier filtering, and data type standardization\. ~~For some reasons, this will clear all data under some cases~~

- **Core Data Statistics**: Output key data such as data shape, numerical column statistics, missing rate, and categorical column information in the console\.

- **Data Visualization**: Automatically generates distribution histograms, box plots, correlation heatmaps, and mean trend charts, and saves high\-definition charts\.

- **Automatic Result Export**: One\-click saving of cleaned datasets for subsequent secondary analysis\.

# II\. Environment Dependencies and Installation

## 2\.1 Operating Environment

This is developed under anaconda.

## 2\.2 Dependency Library Installation

Open the command line terminal and execute the following command to install all dependency libraries with one click:

```bash
pip install pandas numpy matplotlib
```

# III\. Quick Start

## 3\.1 File Preparation

Place the tool script in the same folder as the CSV file to be processed for easy path input; you can also use the absolute path of the CSV file\.

## 3\.2 Basic Usage Command

Execute with default parameters \(automatic duplicate removal, median filling of missing values, outlier filtering by 3σ principle\):

```bash
python main.py your_data_file.csv
```

## 3\.3 Custom Parameter Usage

Adjust the cleaning rules according to the data situation\. Example commands are as follows:

- Fill missing values with mean \+ do not filter outliers

- Directly delete rows with missing values \+ do not remove duplicates \+ 2σ outlier determination

# IV\. Output Result Description
## 4\.1 File Export

- Cleaned data: Automatically saved to the same directory as the original CSV file, named in the format `original\_file\_name\_cleaned\.csv`

- Visualization charts: High\-definition PNG format, saved as `visualization\_results\.png`, including four core charts that can be directly used in data analysis reports

