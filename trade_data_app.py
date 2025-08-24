import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import random

# Page configuration
st.set_page_config(
    page_title="Vietnam Trade Data Marketplace",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.metric-card {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #ff6b6b;
}
.data-package {
    background-color: #ffffff;
    padding: 1.5rem;
    border-radius: 0.5rem;
    border: 1px solid #e1e5e9;
    margin: 1rem 0;
}
.price-tag {
    background-color: #00ff88;
    color: #000000;
    padding: 0.3rem 0.8rem;
    border-radius: 1rem;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Sample data for demonstration
@st.cache_data
def load_sample_trade_data():
    """Load sample Vietnam trade data"""
    products = [
        "Điều khô", "Cà phê", "Gạo", "Thủy sản", "Dệt may", "Giày dép", 
        "Điện tử", "Máy móc", "Cao su", "Hạt tiêu", "Rau quả", "Thịt heo",
        "Ô tô", "Xăng dầu", "Phân bón", "Thép", "Plastic", "Gỗ và sản phẩm gỗ"
    ]
    
    countries = [
        "Hoa Kỳ", "Trung Quốc", "Nhật Bản", "Hàn Quốc", "Singapore", 
        "Thái Lan", "Malaysia", "Đức", "Anh", "Pháp", "Úc", "Ấn Độ",
        "Indonesia", "Philippines", "Canada", "Nga", "Brazil", "Mexico"
    ]
    
    data = []
    for _ in range(500):
        data.append({
            'Ngày': pd.Timestamp.now() - timedelta(days=random.randint(0, 365)),
            'Sản phẩm': random.choice(products),
            'Quốc gia': random.choice(countries),
            'Loại': random.choice(['Xuất khẩu', 'Nhập khẩu']),
            'Giá trị (USD)': random.randint(10000, 10000000),
            'Khối lượng (Tấn)': random.randint(1, 10000),
            'Công ty': f"Công ty {random.choice(['ABC', 'XYZ', 'DEF', 'GHI', 'JKL'])} {random.randint(1, 100)}",
            'Cảng': random.choice(['Cảng Sài Gòn', 'Cảng Hải Phòng', 'Cảng Đà Nẵng', 'Cảng Cần Thơ'])
        })
    
    return pd.DataFrame(data)

# Navigation
st.sidebar.title("🌍 Vietnam Trade Data")
st.sidebar.markdown("---")

page = st.sidebar.selectbox(
    "Điều hướng:",
    ["Trang chủ", "Mua dữ liệu", "Bán dữ liệu", "Báo cáo thị trường", "Tài khoản"]
)

# Main pages
if page == "Trang chủ":
    st.title("🌍 Vietnam Trade Data Marketplace")
    st.markdown("**Nền tảng mua bán dữ liệu xuất nhập khẩu Việt Nam hàng đầu**")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="📊 Gói dữ liệu",
            value="1,247",
            delta="43 gói mới tuần này"
        )
    
    with col2:
        st.metric(
            label="🏢 Công ty được theo dõi",
            value="15,890",
            delta="234 công ty mới"
        )
    
    with col3:
        st.metric(
            label="🌏 Quốc gia đối tác",
            value="187",
            delta="Toàn cầu"
        )
    
    with col4:
        st.metric(
            label="💰 Tổng giá trị giao dịch",
            value="$2.4B",
            delta="8.5% tăng so với tháng trước"
        )
    
    st.markdown("---")
    
    # Featured data packages
    st.subheader("📦 Gói dữ liệu nổi bật")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="data-package">
            <h4>🥥 Dữ liệu Xuất khẩu Điều</h4>
            <p>Dữ liệu chi tiết về xuất khẩu điều từ Việt Nam ra toàn cầu trong 12 tháng qua</p>
            <ul>
                <li>2,847 giao dịch xuất khẩu</li>
                <li>67 quốc gia đích</li>
                <li>Thông tin giá, khối lượng, công ty</li>
                <li>Cập nhật hàng ngày</li>
            </ul>
            <span class="price-tag">$299/tháng</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="data-package">
            <h4>📱 Dữ liệu Nhập khẩu Điện tử</h4>
            <p>Thông tin nhập khẩu thiết bị điện tử vào Việt Nam từ các nước châu Á</p>
            <ul>
                <li>1,456 giao dịch nhập khẩu</li>
                <li>23 nước xuất khẩu</li>
                <li>Phân tích xu hướng giá</li>
                <li>API tích hợp</li>
            </ul>
            <span class="price-tag">$449/tháng</span>
        </div>
        """, unsafe_allow_html=True)
    
    # Market overview chart
    st.subheader("📈 Tổng quan thị trường xuất nhập khẩu")
    
    # Sample chart data
    months = pd.date_range(start='2024-01-01', periods=12, freq='ME')
    export_values = np.random.randint(1500, 2500, 12)
    import_values = np.random.randint(1200, 2000, 12)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=months,
        y=export_values,
        mode='lines+markers',
        name='Xuất khẩu',
        line=dict(color='#00ff88', width=3)
    ))
    fig.add_trace(go.Scatter(
        x=months,
        y=import_values,
        mode='lines+markers',
        name='Nhập khẩu',
        line=dict(color='#ff6b6b', width=3)
    ))
    
    fig.update_layout(
        title="Giá trị xuất nhập khẩu Việt Nam (Triệu USD)",
        xaxis_title="Tháng",
        yaxis_title="Giá trị (Triệu USD)",
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "Mua dữ liệu":
    st.title("🛒 Mua dữ liệu xuất nhập khẩu")
    
    # Search and filter
    col1, col2, col3 = st.columns(3)
    
    with col1:
        search_term = st.text_input("🔍 Tìm kiếm sản phẩm", placeholder="VD: điều, cà phê, dệt may...")
    
    with col2:
        trade_type = st.selectbox("Loại giao dịch", ["Tất cả", "Xuất khẩu", "Nhập khẩu"])
    
    with col3:
        price_range = st.selectbox("Khoảng giá", ["Tất cả", "$0-100", "$100-500", "$500-1000", "$1000+"])
    
    st.markdown("---")
    
    # Data packages grid
    st.subheader("📊 Gói dữ liệu có sẵn")
    
    packages = [
        {
            "title": "🥥 Xuất khẩu Điều toàn cầu",
            "description": "Dữ liệu xuất khẩu điều từ Việt Nam ra 67 quốc gia",
            "records": "2,847 bản ghi",
            "period": "12 tháng qua",
            "price": "$299",
            "rating": "⭐⭐⭐⭐⭐ (47 đánh giá)"
        },
        {
            "title": "☕ Xuất khẩu Cà phê",
            "description": "Thông tin chi tiết xuất khẩu cà phê Việt Nam",
            "records": "1,923 bản ghi", 
            "period": "6 tháng qua",
            "price": "$199",
            "rating": "⭐⭐⭐⭐⭐ (31 đánh giá)"
        },
        {
            "title": "🍚 Xuất khẩu Gạo",
            "description": "Dữ liệu gạo xuất khẩu các loại từ Việt Nam",
            "records": "3,456 bản ghi",
            "period": "18 tháng qua", 
            "price": "$399",
            "rating": "⭐⭐⭐⭐ (28 đánh giá)"
        },
        {
            "title": "📱 Nhập khẩu Điện tử",
            "description": "Thiết bị điện tử nhập khẩu vào Việt Nam",
            "records": "1,456 bản ghi",
            "period": "9 tháng qua",
            "price": "$449", 
            "rating": "⭐⭐⭐⭐⭐ (52 đánh giá)"
        },
        {
            "title": "👗 Xuất khẩu Dệt may",
            "description": "Dữ liệu xuất khẩu ngành dệt may Việt Nam",
            "records": "4,123 bản ghi",
            "period": "24 tháng qua",
            "price": "$549",
            "rating": "⭐⭐⭐⭐ (35 đánh giá)"
        },
        {
            "title": "🦐 Xuất khẩu Thủy sản",
            "description": "Thông tin xuất khẩu tôm, cá và hải sản",
            "records": "2,234 bản ghi",
            "period": "15 tháng qua",
            "price": "$349",
            "rating": "⭐⭐⭐⭐⭐ (41 đánh giá)"
        }
    ]
    
    cols = st.columns(2)
    
    for i, package in enumerate(packages):
        with cols[i % 2]:
            with st.container():
                st.markdown(f"""
                <div class="data-package">
                    <h4>{package['title']}</h4>
                    <p>{package['description']}</p>
                    <p><strong>📊 {package['records']}</strong> | <strong>📅 {package['period']}</strong></p>
                    <p>{package['rating']}</p>
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 1rem;">
                        <span class="price-tag">{package['price']}/tháng</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                col_a, col_b = st.columns(2)
                with col_a:
                    if st.button(f"👁️ Xem mẫu", key=f"preview_{i}"):
                        st.info("Đang tải dữ liệu mẫu...")
                with col_b:
                    if st.button(f"🛒 Mua ngay", key=f"buy_{i}"):
                        st.success(f"Đã thêm '{package['title']}' vào giỏ hàng!")

elif page == "Bán dữ liệu":
    st.title("💰 Bán dữ liệu của bạn")
    st.markdown("**Kiếm tiền từ dữ liệu xuất nhập khẩu của bạn**")
    
    # Seller dashboard
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("💰 Doanh thu tháng này", "$2,847", "+23%")
    
    with col2:
        st.metric("📦 Gói đã bán", "47", "+8 gói")
    
    with col3:
        st.metric("⭐ Đánh giá trung bình", "4.8/5", "+0.2")
    
    st.markdown("---")
    
    # Upload new data package
    st.subheader("📤 Đăng bán gói dữ liệu mới")
    
    with st.form("upload_data"):
        col1, col2 = st.columns(2)
        
        with col1:
            package_name = st.text_input("Tên gói dữ liệu", placeholder="VD: Xuất khẩu hạt tiêu Q4/2024")
            category = st.selectbox("Danh mục", [
                "Nông sản", "Thủy sản", "Dệt may", "Điện tử", "Máy móc", 
                "Hóa chất", "Thực phẩm", "Khác"
            ])
            price = st.number_input("Giá bán (USD/tháng)", min_value=50, max_value=10000, value=299)
        
        with col2:
            description = st.text_area("Mô tả gói dữ liệu", height=100)
            data_period = st.selectbox("Thời gian dữ liệu", [
                "1 tháng", "3 tháng", "6 tháng", "12 tháng", "24 tháng"
            ])
            update_frequency = st.selectbox("Tần suất cập nhật", [
                "Hàng ngày", "Hàng tuần", "Hàng tháng", "Theo yêu cầu"
            ])
        
        uploaded_file = st.file_uploader("Tải lên file dữ liệu", type=['csv', 'xlsx'])
        
        if st.form_submit_button("🚀 Đăng bán"):
            if package_name and description and uploaded_file:
                st.success("✅ Gói dữ liệu đã được đăng thành công! Chúng tôi sẽ xem xét trong 24h.")
                st.balloons()
            else:
                st.error("❌ Vui lòng điền đầy đủ thông tin")
    
    # Current listings
    st.subheader("📋 Gói dữ liệu đang bán")
    
    current_listings = [
        {
            "name": "Xuất khẩu điều Q4/2024",
            "price": "$299",
            "sales": 23,
            "revenue": "$6,677",
            "status": "Đang hoạt động"
        },
        {
            "name": "Nhập khẩu phân bón 2024",
            "price": "$199", 
            "sales": 15,
            "revenue": "$2,985",
            "status": "Đang hoạt động"
        },
        {
            "name": "Xuất khẩu dệt may H1/2024",
            "price": "$449",
            "sales": 9,
            "revenue": "$4,041",
            "status": "Tạm dừng"
        }
    ]
    
    df_listings = pd.DataFrame(current_listings)
    st.dataframe(df_listings, use_container_width=True)

elif page == "Báo cáo thị trường":
    st.title("📊 Báo cáo & Phân tích thị trường")
    
    # Load sample data
    trade_data = load_sample_trade_data()
    
    # Key insights
    st.subheader("🎯 Thông tin quan trọng")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_value = trade_data['Giá trị (USD)'].sum() / 1e9
        st.metric("💰 Tổng giá trị", f"${total_value:.1f}B")
    
    with col2:
        top_product = str(trade_data['Sản phẩm'].value_counts().index[0])
        st.metric("🏆 Sản phẩm hàng đầu", top_product)
    
    with col3:
        top_country = str(trade_data['Quốc gia'].value_counts().index[0])
        st.metric("🌍 Đối tác hàng đầu", top_country)
    
    with col4:
        export_ratio = (trade_data['Loại'] == 'Xuất khẩu').mean() * 100
        st.metric("📈 Tỷ lệ xuất khẩu", f"{export_ratio:.1f}%")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Top 10 sản phẩm xuất nhập khẩu")
        product_counts = trade_data['Sản phẩm'].value_counts().head(10)
        fig = px.bar(
            x=product_counts.values,
            y=product_counts.index,
            orientation='h',
            title="Số lượng giao dịch theo sản phẩm"
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Phân bố theo quốc gia")
        country_counts = trade_data['Quốc gia'].value_counts().head(8)
        fig = px.pie(
            values=country_counts.values,
            names=country_counts.index,
            title="Giao dịch theo quốc gia đối tác"
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Export vs Import analysis
    st.subheader("📊 Phân tích xuất khẩu vs nhập khẩu")
    
    trade_summary = trade_data.groupby(['Loại', 'Sản phẩm'])['Giá trị (USD)'].sum().reset_index()
    
    fig = px.treemap(
        trade_summary,
        path=[px.Constant("Vietnam Trade"), 'Loại', 'Sản phẩm'],
        values='Giá trị (USD)',
        title="Cơ cấu giá trị xuất nhập khẩu theo sản phẩm"
    )
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    # Data table
    st.subheader("📋 Dữ liệu mẫu")
    st.dataframe(trade_data.head(100), use_container_width=True)

elif page == "Tài khoản":
    st.title("👤 Quản lý tài khoản")
    
    # User info
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.image("https://via.placeholder.com/150", width=150)
        st.markdown("**Lê Đức Lực**")
        st.markdown("📧 leduc.luc@royallegend.vn")
        st.markdown("🏢 Royal Legend JSC")
        st.markdown("📅 Thành viên từ: Jan 2024")
    
    with col2:
        st.subheader("📊 Thống kê tài khoản")
        
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.metric("📦 Gói đã mua", "12")
        with col_b:
            st.metric("💰 Đã chi tiêu", "$3,247")
        with col_c:
            st.metric("🎯 Điểm tín dụng", "850")
    
    # Subscription management
    st.subheader("📋 Gói dữ liệu đang sử dụng")
    
    subscriptions = [
        {
            "Gói dữ liệu": "Xuất khẩu Điều",
            "Giá": "$299/tháng",
            "Hết hạn": "2024-02-15",
            "Trạng thái": "Hoạt động"
        },
        {
            "Gói dữ liệu": "Nhập khẩu Điện tử",
            "Giá": "$449/tháng", 
            "Hết hạn": "2024-01-28",
            "Trạng thái": "Sắp hết hạn"
        }
    ]
    
    df_subs = pd.DataFrame(subscriptions)
    st.dataframe(df_subs, use_container_width=True)
    
    # Settings
    st.subheader("⚙️ Cài đặt")
    
    with st.form("settings"):
        notifications = st.checkbox("📧 Nhận thông báo email", value=True)
        auto_renew = st.checkbox("🔄 Tự động gia hạn gói", value=True)
        data_format = st.selectbox("📄 Định dạng dữ liệu ưa thích", ["CSV", "Excel", "JSON", "API"])
        
        if st.form_submit_button("💾 Lưu cài đặt"):
            st.success("✅ Đã lưu cài đặt thành công!")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("**Vietnam Trade Data** v1.0")
st.sidebar.markdown("🏢 Royal Legend JSC")
st.sidebar.markdown(f"🕒 {datetime.now().strftime('%Y-%m-%d %H:%M')}")