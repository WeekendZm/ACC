import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

def load_data(file_path):
    try:
        df = pd.read_csv(file_path, encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(file_path, encoding="gbk")
    return df


def plot_year_trend(df):
    value_columns = ["NET OPERATING REVENUES", "Gross profit", "Net income"]

    missing_cols = [col for col in value_columns if col not in df.columns]
    if missing_cols:
        print(f"missing cols：{missing_cols}")
        return

    df['Year'] = pd.to_datetime(df['Time'], errors='coerce').dt.year
    df_plot = df.dropna(subset=['Year']).copy()
    if df_plot.empty:
        print("no valid year data")
        return

    for col in value_columns:
        df_plot[col] = pd.to_numeric(df_plot[col].astype(str).str.replace(',', ''), errors='coerce')

    df_plot = df_plot.sort_values('Year')

    plt.figure(figsize=(14, 8))

    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']  # 蓝、橙、绿
    markers = ['o', 's', '^']
    for idx, col in enumerate(value_columns):
        plot_data = df_plot.dropna(subset=[col])
        if plot_data.empty:
            continue

        plt.plot(
            plot_data['Year'],
            plot_data[col],
            marker=markers[idx],
            linewidth=3,
            markersize=7,
            label=col,
            color=colors[idx],
            alpha=0.9
        )

    plt.title('Financial Indicators Yearly Trend', fontsize=16, fontweight='bold')
    plt.xlabel('Year', fontsize=12, fontweight='bold')
    plt.ylabel('Amount', fontsize=12, fontweight='bold')
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.legend(loc='upper left', bbox_to_anchor=(1, 1), fontsize=11)
    plt.tight_layout()

    plt.savefig("financial_trend.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("plot saved as：financial_trend.png")


def main():
    import sys
    file_path = sys.argv[1]
    df = load_data(file_path)
    plot_year_trend(df)


if __name__ == "__main__":
    main()
