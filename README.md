# 🧹 Marketing Campaign Dataset Cleaning

This  involves cleaning the `marketing_campaign.csv` dataset using Python and pandas. The dataset was tab-separated and required several preprocessing steps to make it clean and ready for analysis.

---

## ✅ What I Did

1. **Loaded the dataset** using the correct separator (`\t`).
2. **Cleaned column headers** by converting to lowercase and replacing spaces with underscores.
3. **Checked missing values** before cleaning.
4. **Removed duplicate rows** from the dataset.
5. **Standardized text values** by stripping whitespaces and converting to lowercase.
6. **Converted the `dt_customer` column** to datetime format and changed it to `dd-mm-yyyy`.
7. **Filled missing values** in the `income` column with the median.
8. **Converted data types** for object columns to numeric where possible.
9. **Checked for missing values again** after cleaning.
10. **Saved the cleaned dataset** to a new CSV file (`cleaned_marketing_campaign.csv`).

---

## 📷 Output Screenshot

![Cleaned Data Output](./cleaned_view.png)



---

## ⚙️ How to Run
```bash
pip install pandas
python clean_data.py
