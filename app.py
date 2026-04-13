import streamlit as st
import pandas as pd

# 1. Sahifa sarlavhasi va dizayni
st.set_page_config(page_title="Bank Omonat Hisoblagich", page_icon="📈")

st.title("🏦 Bank Omonat Foizlarini Hisoblash")
st.markdown("---")

# 2. Ma'lumotlarni kiritish (Yon menyuda)
st.sidebar.header("Kiritish ko'rsatkichlari")
summa = st.sidebar.number_input("Boshlang'ich summa (so'm):", min_value=0, value=5000000, step=100000)
foiz = st.sidebar.slider("Yillik foiz stavkasi (%):", 0, 40, 18)
muddat = st.sidebar.number_input("Muddat (yil):", min_value=1, max_value=20, value=3)

# 3. Hisoblash mantiqi (Murakkab foiz)
st.subheader("📊 Hisob-kitob natijalari")

yillar = list(range(muddat + 1))
qiymatlar = []
for t in yillar:
    qiymat = summa * (1 + foiz / 100) ** t
    qiymatlar.append(qiymat)

yakuniy_summa = qiymatlar[-1]
sof_foyda = yakuniy_summa - summa

# 4. Natijalarni chiroyli bloklarda ko'rsatish
col1, col2 = st.columns(2)
col1.metric("Umumiy summa", f"{yakuniy_summa:,.0f} so'm")
col2.metric("Sof foyda", f"{sof_foyda:,.0f} so'm", f"+{foiz}%")

# 5. Grafik va Jadval
st.write("### O'sish dinamikasi")
df = pd.DataFrame({
    "Yil": yillar,
    "Balans (so'm)": qiymatlar
})

# Grafik qismi
st.line_chart(df.set_index("Yil"))

# Jadval qismi
if st.checkbox("Yillar kesimidagi jadvalni ko'rish"):
    st.dataframe(df.style.format({"Balans (so'm)": "{:,.0f}"}))

st.success("✅ Hisob-kitob muvaffaqiyatli bajarildi!")
