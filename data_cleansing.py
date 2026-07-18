import pandas as pd

def clean_hr_data(file_path):
    print("Memulai proses Data Cleansing...")
    
    # 1. Load Data Mentah (Gunakan read_excel untuk file .xlsx)
    try:
        df = pd.read_excel(file_path)
        print(f"Data awal termuat: {len(df)} baris.")
    except FileNotFoundError:
        print(f"Error: File '{file_path}' tidak ditemukan. Pastikan nama file sudah benar.")
        return None

    # 2. Menghapus Data Duplikat
    df = df.drop_duplicates()
    
    # 3. Standarisasi Teks
    df['business_unit'] = df['business_unit'].str.strip().str.title()
    df['status_clean'] = df['status_clean'].str.strip().str.lower()
    df['job_level'] = df['job_level'].str.strip().str.title()
    
    # 4. Penanganan Missing Values
    df = df.dropna(subset=['premium_paid', 'claim_amount'])
    
    # 5. Filtering Data Transaksi Valid
    df_clean = df[df['status_clean'] == 'complete']
    
    # 6. Export Data Bersih ke CSV Baru
    output_name = "hr_insurance_benefit_clean.csv"
    df_clean.to_csv(output_name, index=False)
    
    print(f"Data Cleansing selesai! Data bersih tersisa: {len(df_clean)} baris.")
    print(f"File berhasil disimpan sebagai: {output_name}")
    
    return df_clean

# Mengeksekusi fungsi di atas (Gunakan .xlsx jika file mentahnya Excel)
if __name__ == "__main__":
    clean_data = clean_hr_data("HR Insurance Benefit Data.xlsx")
