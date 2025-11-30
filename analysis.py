import pandas as pd

# Đọc file dữ liệu
df = pd.read_csv("data.csv")

# Tách nhóm
nhom_no_xau = df[df['NoXau'] == 1]
nhom_tra_tot = df[df['NoXau'] == 0]

# Tìm manh mối
max_bad = nhom_no_xau['ThuNhap'].max()
min_good = nhom_tra_tot['ThuNhap'].min()

print(f"Nguoi giau nhat nhom No Xau: {max_bad}")
print(f"Nguoi ngheo nhat nhom Tra Tot: {min_good}")

# Tính toán
threshold = (max_bad + min_good) / 2
print(f"---------------------------------------")
print(f"KET QUA: Nguong an toan la: {threshold}")