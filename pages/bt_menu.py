import streamlit as st

st.set_page_config(
    layout="wide",
    page_title="Bài tập streamlit menu",
    menu_items= {
        "About": "https://cybersoft.edu.vn"
    }                   
)

#markdown > ẩn menu tự động
st.markdown("""
    <style>
        [data-testid="stSidebarNav"] {
            display: none;
        }
    </style>
""", unsafe_allow_html=True)

st.sidebar.header("Menu")
# with st.sidebar:
#     select_menu = st.radio("Điều hướng", ["Trang chủ", "Báo cáo","Người dùng", "Cài đặt"])
st.sidebar.page_link("home.py",label="Điều hướng")
st.sidebar.page_link("pages/test.py",label="Báo cáo")
st.sidebar.page_link("pages/test.py",label="Người dùng")
st.sidebar.page_link("pages/test.py",label="Cài đặt")
st.sidebar.page_link("pages/bt_menu.py",label="Bài tập menu")

#wraptext:
hoa_don = {
        "Món ăn": ["Gà rán", "Burger bò", "Khoai tây chiên", "Pepsi", "Kem vani"],
        "Đơn giá (VNĐ)": [35_000, 45_000, 25_000, 15_000, 20_000],
        "Số lượng": [0, 0, 0, 0, 0],
        "Thành tiền (VNĐ)": [0, 0, 0, 0, 0]
    }
with st.container():
    st.header("MENU KFC MINI")
    col_mon, col_hoadon = st.columns(2)
    n = len(hoa_don["Món ăn"])
    with col_mon:
        frm_chon_mon = st.form("frm_chon_mon")
        # sl = [0, 0, 0, 0, 0]
        with frm_chon_mon:
            st.subheader("Chọn món ăn:")
            for i in range(n):
                hoa_don["Số lượng"][i] = st.number_input(f"{hoa_don["Món ăn"][i]} ({format(hoa_don["Đơn giá (VNĐ)"][i], ",")} VNĐ)",max_value=10,min_value=0,value=0,step=1)
            btn = frm_chon_mon.form_submit_button("Đặt món")
    with col_hoadon:
        st.subheader("Hóa đơn của bạn:")
        for i in range(n):
                hoa_don["Thành tiền (VNĐ)"][i] = hoa_don["Số lượng"][i] * hoa_don["Đơn giá (VNĐ)"][i]
        st.table(hoa_don)
        tong_tien = 0
        for item in hoa_don["Thành tiền (VNĐ)"]:
            tong_tien += item
        st.subheader(f"Tổng hoá đơn: {format(tong_tien, ",")} VNĐ") 