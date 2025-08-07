
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="反应转化率计算器", page_icon="⚗️")

st.title("⚗️ 反应转化率计算器")
st.markdown("输入初始浓度和终止浓度，点击按钮即可计算转化率并绘制浓度柱状图。")

C0 = st.number_input("初始浓度 (mol/L)", min_value=0.0, value=2.5, step=0.1)
C1 = st.number_input("终止浓度 (mol/L)", min_value=0.0, value=0.8, step=0.1)

if st.button("计算转化率"):
    if C0 == 0:
        st.error("初始浓度不能为 0")
    else:
        conversion = (C0 - C1) / C0 * 100
        st.success(f"✅ 转化率：{conversion:.2f} %")

        # 画图
        fig, ax = plt.subplots()
        ax.bar(["初始浓度", "终止浓度"], [C0, C1], color=["green", "red"])
        ax.set_ylabel("mol/L")
        ax.set_title("反应前后浓度对比图")
        ax.grid(True)
        st.pyplot(fig)
