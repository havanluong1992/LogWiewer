import streamlit as st
import pandas as pd
import io

# Cấu hình trang với giao diện rộng và tiêu đề
st.set_page_config(
    page_title="AI Log File Splitter | Xử lý dữ liệu",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Thêm CSS tùy chỉnh để làm đẹp giao diện
st.markdown("""
<style>
    .main-header {
        font-family: 'Inter', sans-serif;
        font-size: 2.8rem;
        font-weight: 800;
        text-align: center;
        background: -webkit-linear-gradient(45deg, #1E40AF, #10B981);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding-bottom: 10px;
    }
    .sub-header {
        font-family: 'Inter', sans-serif;
        font-size: 1.2rem;
        color: #4B5563;
        text-align: center;
        margin-bottom: 35px;
    }
    .stDownloadButton>button {
        background: linear-gradient(135deg, #3B82F6 0%, #2563EB 100%);
        color: white;
        border-radius: 8px;
        padding: 12px 24px;
        font-size: 1.1rem;
        font-weight: 600;
        transition: all 0.3s ease;
        border: none;
        box-shadow: 0 4px 6px -1px rgba(59, 130, 246, 0.4), 0 2px 4px -1px rgba(59, 130, 246, 0.2);
        width: 100%;
    }
    .stDownloadButton>button:hover {
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(59, 130, 246, 0.5), 0 4px 6px -2px rgba(59, 130, 246, 0.3);
        color: white;
    }
    .info-box {
        background-color: #F3F4F6;
        border-left: 6px solid #3B82F6;
        padding: 20px;
        border-radius: 8px;
        margin-bottom: 20px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }
    .info-box h4 {
        color: #1F2937;
        margin-top: 0;
    }
    .info-box li {
        color: #374151;
        margin-bottom: 8px;
    }
</style>
""", unsafe_allow_html=True)

# Tiêu đề chính
st.markdown('<div class="main-header">🚀 Tự Động Hóa Log File: Trích Xuất AxB</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">AI tự động quét, loại bỏ ký tự thừa và tách dữ liệu kích thước thành các cột số liệu chuẩn xác.</div>', unsafe_allow_html=True)

# Sidebar để hướng dẫn
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2040/2040504.png", width=120)
    st.markdown("### 🌟 Tính năng ưu việt")
    st.markdown("""
    - **Tự động 100%:** Quét toàn bộ file để tìm khuôn mẫu \`AxB\` (vd: \`0.064x0.06;\`).
    - **Làm sạch thông minh:** Bỏ qua dấu chấm phẩy, khoảng trắng.
    - **Độ chính xác cao:** Tách thành nội dung 2 cột \`_X\` và \`_Y\`.
    - **Xuất file dễ dàng:** Cắm thẳng vào Excel mà không cần định dạng lại.
    """)
    st.markdown("---")
    st.markdown("### ⚙️ Cài đặt từ khóa tách riêng")
    keywords_input = st.text_input("Các ký tự cần tách (vd: OK, NG)", value="OK, NG")
    settingsKeywords = [k.strip() for k in keywords_input.split(',') if k.strip()]
    st.markdown("---")
    st.markdown("💡 *Định dạng hỗ trợ: .xlsx, .xls, .csv*")

# Khu vực upload file
st.markdown("### 📂 Bước 1: Tải lên file dữ liệu của bạn")
uploaded_file = st.file_uploader("Kéo thả file vào đây hoặc nhấn duyệt", type=["xlsx", "xls", "csv"], label_visibility="collapsed")

if uploaded_file is not None:
    st.markdown("---")
    with st.spinner("⏳ Đang phân tích dữ liệu bằng AI..."):
        try:
            # Load dữ liệu
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
                if len(df.columns) == 1 and len(df) > 0:
                    try:
                        uploaded_file.seek(0)
                        first_line = uploaded_file.readline().decode('utf-8')
                        uploaded_file.seek(0)
                        if '\t' in first_line:
                            df = pd.read_csv(uploaded_file, sep='\t')
                        elif ';' in first_line:
                            df = pd.read_csv(uploaded_file, sep=';')
                        elif '  ' in first_line:
                            df = pd.read_csv(uploaded_file, sep=r'\s{2,}', engine='python')
                    except Exception:
                        pass
            else:
                df = pd.read_excel(uploaded_file)
                
            col1, col2 = st.columns([1, 1])
            with col1:
                st.markdown("### 📊 Dữ liệu gốc")
                st.dataframe(df.head(10), use_container_width=True)

            # Thuật toán xử lý AI
            res_cols = []
            found_any = False
            processed_stats = []
            
            # Quét từng cột trong DataFrame
            for col in df.columns:
                # 1. Kiểm tra xem cột này có phải là cột CHỈ CHỨA DUY NHẤT chữ "x" đứng 1 mình không
                is_standalone_x = False
                if df[col].dtype == 'object':
                    unique_vals = df[col].dropna().astype(str).str.strip().str.lower().unique()
                    unique_vals_no_empty = [v for v in unique_vals if v != '']
                    if len(unique_vals_no_empty) == 1 and unique_vals_no_empty[0] in ['x', '×', '*']:
                        is_standalone_x = True
                        
                if str(col).strip().lower() in ['x', '×', '*'] and df[col].dropna().empty:
                    is_standalone_x = True
                    
                if is_standalone_x:
                    continue  # Loại bỏ cột chứa ký tự "x" đứng 1 mình
                
                res_cols.append(df[col])
                if df[col].dtype == 'object':
                    # Trích xuất toàn bộ dữ liệu nhiều cặp AxB
                    extracted = df[col].astype(str).str.extractall(r'([-+]?\d*\.?\d+)\s*[xX×\*]\s*([-+]?\d*\.?\d+)')
                    if not extracted.empty:
                        found_any = True
                        success_count = len(extracted.index.get_level_values(0).unique())
                        processed_stats.append(f"Cột **{col}**: Nhận diện & tách {success_count} dòng")
                        
                        unstacked = extracted.unstack().reindex(df.index)
                        num_pairs = unstacked.shape[1] // 2
                        
                        for k in range(num_pairs):
                            try:
                                X_series = pd.to_numeric(unstacked[(0, k)], errors='coerce')
                            except KeyError:
                                X_series = pd.Series(index=df.index, dtype=float)
                                
                            try:
                                Y_series = pd.to_numeric(unstacked[(1, k)], errors='coerce')
                            except KeyError:
                                Y_series = pd.Series(index=df.index, dtype=float)
                                
                            suffixX = "_X" if k == 0 else f"_X{k+1}"
                            suffixY = "_Y" if k == 0 else f"_Y{k+1}"
                            
                            X_series.name = f"{col}{suffixX}"
                            Y_series.name = f"{col}{suffixY}"
                            
                            res_cols.extend([X_series, Y_series])
                    
                        # 2. Trích xuất Ký tự riêng theo Setting (CHỈ ÁP DỤNG CHO CỘT CÓ CHỨA AxB)
                        col_str = df[col].astype(str)
                        for kw in settingsKeywords:
                            contains_kw = col_str.str.contains(kw, regex=False, na=False)
                            if contains_kw.any():
                                # Tạo cột mới chứa giá trị rỗng
                                kw_series = pd.Series([""] * len(df), index=df.index, name=f"{col}_{kw}")
                                # Điền keyword vào những dòng có chứa keyword
                                kw_series[contains_kw] = kw
                                res_cols.append(kw_series)
                                
                                success_count = contains_kw.sum()
                                processed_stats.append(f"Cột **{col}**: Nhận diện & tách {success_count} trường hợp '{kw}'")
            
            # Cập nhật DataFrame mới
            df_processed = pd.concat(res_cols, axis=1)
            
            with col2:
                st.markdown("### ✨ Dữ liệu sau xử lý")
                st.dataframe(df_processed.head(10), use_container_width=True)
            
            st.markdown("---")
            if found_any:
                st.success("✅ **Hệ thống đã nhận diện được cột chứa dữ liệu AxB và tách thành công!**")
                
                with st.expander("📌 Xem chi tiết tài nguyên đã xử lý"):
                    for stat in processed_stats:
                        st.markdown(f"- {stat}")
                
                # Tạo file tải về
                st.markdown("### 📥 Bước 2: Tải kết quả về máy")
                output = io.BytesIO()
                with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
                    df_processed.to_excel(writer, index=False, sheet_name='Sheet1')
                processed_data = output.getvalue()
                
                # Nút download nổi bật
                col_btn_1, col_btn_2, col_btn_3 = st.columns([1, 2, 1])
                with col_btn_2:
                    st.download_button(
                        label="⬇️ TẢI XUỐNG DỮ LIỆU EXCEL (.xlsx) ⬇️",
                        data=processed_data,
                        file_name=f"Processed_{uploaded_file.name.split('.')[0]}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
            else:
                st.warning("⚠️ **Hệ thống AI đã quét toàn bộ bản ghi nhưng không phát hiện định dạng AxB.** Hãy kiểm tra lại file đầu vào.")

        except Exception as e:
            st.error(f"❌ Thuật toán gặp lỗi khi đọc file của bạn. Chi tiết: `{str(e)}`")
else:
    # Hướng dẫn hiển thị khi chưa có file
    st.markdown("""
    <div class="info-box">
        <h4>👋 Hướng dẫn sử dụng hệ thống</h4>
        <ol>
            <li>Chuẩn bị file chứa các thông số kích thước, log máy bị dính liền (Ví dụ: <code>0.064x0.06;</code>, <code>12.5 X 8.1 </code>).</li>
            <li>Thả file ngay vào khu vực Upload phía trên.</li>
            <li>Thuật toán Regex sẽ tự động tìm kiếm, làm sạch và tách mọi giá trị <code>A x B</code> thành hai cột riêng rẽ là <code>_X</code> và <code>_Y</code> với định dạng số chính xác chuẩn chuyên gia.</li>
            <li>Lấy luôn file Excel đã được AI dọn dẹp để lên báo cáo hoặc đưa xuống nhà máy!</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)
