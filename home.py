import streamlit as st

st.set_page_config(
    layout="wide",
    page_title="Bài tập streamlit layout",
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

with st.container():
    st.header("Admin Dashboard")
    cols = st.columns(4)
    with cols[0]:
        st.metric("Doanh thu hôm nay","đ 12.5M", "+5%")
    with cols[1]:
        st.metric("Người dùng mới","327", "+5%")
    with cols[2]:
        st.metric("Đơn hàng","142", "-3%")
    with cols[3]:
        st.metric("Tỷ lệ chuyển đổi","3.8%", "+0.4%")

st.markdown("<hr />",True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Doanh thu 7 ngày gần nhất")
    st.line_chart([6, 14, 5, 15, 10])
with col2:
    st.subheader("Số lượng đơn theo trạng thái")
    st.bar_chart([15, 35, 53, 16])