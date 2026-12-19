
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

tieu_de = ["Họ và tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ"]

nguoi1 = ["Phạm An Bình", 9, 8, 8.5]
nguoi2 = ["Nguyễn An Khánh", 8, 7.5, 8]
nguoi3 = ["Lâm Thanh Hà", 7.5, 8, 7]
nguoi4 = ["Nguyễn Chí Dũng", 9.5, 9, 9]
nguoi5 = ["Bùi Thị Hà Lan", 8.5, 7, 7.5]
nguoi6 = ["Mai Thanh Đào", 7, 6.5, 7]
nguoi7 = ["Phạm Hà Thanh Châu", 8, 8.5, 9]
nguoi8 = ["Bùi Chí Nam", 6.5, 7, 7.5]
nguoi9 = ["Tăng Thanh Phúc", 9, 8, 7.5]
nguoi10 = ["Nguyễn Mai Trang", 8.5, 9, 9.5]

ds = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5,
      nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]

df = pd.DataFrame(ds, columns=tieu_de)

tongket = []

for item in ds:
    diem = item[1]*0.2 + item[2]*0.3 + item[3]*0.5
    tongket.append(round(diem, 2))

df["Tổng kết"] = tongket

xeploai = []

for diem in tongket:
    if diem >= 8.5:
        loai = "Giỏi"
    elif diem >= 7:
        loai = "Khá"
    elif diem >= 5:
        loai = "Trung bình"
    else:
        loai = "Yếu"
    xeploai.append(loai)

df["Xếp loại"] = xeploai

st.subheader("1. Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

diem_tb = sum(tongket) / len(tongket)
diem_cao_nhat = max(tongket)
diem_thap_nhat = min(tongket)

st.subheader("2. Thống kê kết quả")

st.write("Điểm tổng kết trung bình của lớp:", round(diem_tb, 2))
st.write("Điểm cao nhất:", diem_cao_nhat)

for i in range(len(ds)):
    if tongket[i] == diem_cao_nhat:
        st.write("Sinh viên có điểm cao nhất:", ds[i][0])

st.write("Điểm thấp nhất:", diem_thap_nhat)

for i in range(len(ds)):
    if tongket[i] == diem_thap_nhat:
        st.write("Sinh viên có điểm thấp nhất:", ds[i][0])

dem = 0

for diem in tongket:
    if diem >= 5:
        dem = dem + 1

st.write("Số sinh viên đạt:", dem)

st.subheader("3. Tra cứu điểm sinh viên")

chon = st.selectbox("Chọn sinh viên", df["Họ và tên"])

for i in range(len(ds)):
    if ds[i][0] == chon:
        st.write("Họ và tên:", ds[i][0])
        st.write("Điểm chuyên cần:", ds[i][1])
        st.write("Điểm giữa kỳ:", ds[i][2])
        st.write("Điểm cuối kỳ:", ds[i][3])
        st.write("Điểm tổng kết:", tongket[i])
        st.write("Xếp loại:", xeploai[i])

st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df["Họ và tên"], df["Tổng kết"])
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
ax.set_xlim(0, 10)
plt.tight_layout()

st.pyplot(fig)

st.write("---")
st.write("Người thực hiện: THAY_HO_TEN_CUA_BAN")
st.write("MSSV: THAY_MSSV_CUA_BAN")
