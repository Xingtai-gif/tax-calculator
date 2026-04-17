import streamlit as st

# 1. 页面配置
st.set_page_config(page_title="税费计算器", page_icon="🧮", layout="centered")

# 2. 自定义 CSS (让界面更好看，模仿版本二的风格)
st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .stButton>button {
        width: 100%;
        background-color: #2196F3;
        color: white;
        font-weight: bold;
        border: none;
        padding: 10px 24px;
        border-radius: 4px;
    }
    .result-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-top: 20px;
    }
    .tax-text { color: #E91E63; font-weight: bold; font-size: 1.2em; }
    .total-text { color: #4CAF50; font-weight: bold; font-size: 1.2em; }
    </style>
""", unsafe_allow_html=True)

# 3. 界面布局
st.title("🧮 智能税费计算器")
st.markdown("### 请输入含税总金额")

# 输入框
amount_input = st.number_input("金额", min_value=0.0, step=100.0, format="%.2f", placeholder="请输入金额...")

# 计算按钮
if st.button("开始计算"):
    if amount_input > 0:
        # --- 核心计算公式 ---
        net_amount = amount_input / 1.09
        tax = net_amount * 0.09
        
        # --- 显示结果 ---
        st.markdown(f"""
            <div class="result-card">
                <p>不含税金额：<b>¥{net_amount:,.2f}</b></p>
                <p class="tax-text">税额 (9%)：¥{tax:,.2f}</p>
                <hr>
                <p class="total-text">原始总额：¥{amount_input:,.2f}</p>
            </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("请输入大于 0 的金额")

# 侧边栏说明
st.sidebar.header("关于")
st.sidebar.info("此计算器使用公式：(金额 / 1.09) * 0.09 进行价税分离。")