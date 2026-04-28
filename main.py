import streamlit as st

# إعدادات واجهة الموقع
st.set_page_config(page_title="مساعد التغذية الذكي", page_icon="🍎")

st.title("🍎 مساعد التغذية والرشاقة الذكي")
st.write("أهلاً بك! أدخل بياناتك بالأسفل للحصول على تحليلك الغذائي.")

# تصميم الواجهة بالأعمدة
col1, col2 = st.columns(2)

with col1:
    weight = st.number_input("📦 الوزن (كيلوجرام)", min_value=10.0, value=70.0)
    height = st.number_input("📏 الطول (سنتيمتر)", min_value=50.0, value=170.0)

with col2:
    age = st.number_input("🎂 العمر (بالسنوات)", min_value=1, value=25)
    gender = st.selectbox("👤 الجنس", ["ذكر", "أنثى"])

st.divider()

if st.button("🚀 احسب النتائج الآن"):
    # حسابات برمجية
    height_m = height / 100
    bmi = weight / (height_m ** 2)
    
    if gender == "ذكر":
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

    # عرض النتائج بشكل جميل
    st.subheader("📊 نتائجك الشخصية:")
    
    res1, res2 = st.columns(2)
    with res1:
        st.metric("مؤشر كتلة الجسم (BMI)", f"{bmi:.1f}")
    with res2:
        st.metric("السعرات المطلوبة (BMR)", f"{int(bmr)} سعرة")

    # تنبيهات ملونة بناءً على النتيجة
    if bmi < 18.5:
        st.warning("التقييم: لديك نحافة.")
    elif 18.5 <= bmi < 25:
        st.success("التقييم: وزنك مثالي، حافظ عليه!")
    else:
        st.error("التقييم: لديك زيادة في الوزن.")
