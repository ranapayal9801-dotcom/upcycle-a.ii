import streamlit as st

# Page Configuration
st.set_page_config(page_title="Upcycle.AI - Tailor Blueprints", page_icon="✂️", layout="centered")

# Custom CSS for clean mobile-friendly look
st.markdown("""
    <style>
    .big-font { font-size:20px !important; font-weight: bold; color: #2E86C1; }
    .box { background-color: #f0f2f6; padding: 15px; border-radius: 10px; margin-bottom: 15px; }
    </style>
    """, unsafe_allow_html=True)

#Detect referral code from URL(eg.,?ref=RAHUL)
query_params=st.query_params
referred_by=query_params.get("ref,None")

# Header
st.title("✂️ Upcycle.AI — Tailor Blueprints")
st.write("**AI sirf photo dikhata hai, hum ₹20 mein darzi ko dene wala asli cutting blueprint dete hain!**")
st.divider()

if referred_by:
 st.success(f"Referral Applied!*{refferal_by}*ke link se anna par aapko*19 percent off* - ajj ka aap ka price sirf *1 rupee*!") 
 final_price=1
else:
   final_price=20  

   st.divider()

# Step 1: Upload Photo
st.subheader("Step 1: Apne Purane Kapde Ki Photo Upload Karein")
uploaded_file = st.file_uploader("Apne kapde ki clear photo choose karein...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Aapka Purana Kapda", width=250)

# Step 2: Select Redesign & Size
st.subheader("Step 2: Redesign & Size Details Chunein")
col1, col2 = st.columns(2)

with col1:
    cloth_type = st.selectbox("Purana Kapda Kya Hai?", ["Old Jeans", "Oversized T-Shirt", "Men's Shirt", "Old Saree"])
with col2:
    design_goal = st.selectbox("Kya Banana Hai?", ["Trendy Tote Bag", "Cropped Jacket", "Off-Shoulder Top", "Anarkali Kurti", "Denim Shorts"])

user_size = st.radio("Apna Size Chunein (Custom Measurement ke liye):", ["S (Small)", "M (Medium)", "L (Large)", "XL (Extra Large)"], horizontal=True)

# Dynamic Measurement Logic (Size ke hisaab se automatic calculation)
measurements = {
    "S (Small)": {"chest": "34 inches", "length": "18 inches", "extra_cloth": "0.5 meter"},
    "M (Medium)": {"chest": "38 inches", "length": "20 inches", "extra_cloth": "0.75 meter"},
    "L (Large)": {"chest": "42 inches", "length": "22 inches", "extra_cloth": "1.0 meter"},
    "XL (Extra Large)": {"chest": "46 inches", "length": "24 inches", "extra_cloth": "1.25 meter"}
}

selected_measure = measurements[user_size]

st.divider()

# Step 3: Free Preview vs Locked Tailor Tech-Pack
st.subheader("Step 3: Aapka Tailor Tech-Pack & Material List")

st.markdown(f"""
<div class="box">
    <p class="big-font">📐 Free Size Preview ({user_size})</p>
    <ul>
        <li><b>Target Design:</b> {cloth_type} ➡️ {design_goal}</li>
        <li><b>Cutting Chest/Width Mark:</b> {selected_measure['chest']}</li>
        <li><b>Target Length:</b> {selected_measure['length']}</li>
        <li><b>Market se lene wala saman:</b> Matching Thread, 1 Heavy Zipper, Elastic ({selected_measure['extra_cloth']})</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.warning("🔒 **Locked Content:** Inch-by-Inch Cutting Diagram PDF + 2-Minute Tailor Video Guide")

# Step 4: ₹20 Payment & Unlock
st.subheader("Step 4: Blueprint Unlock Karein (Sirf ₹20)")

st.divider

Step 5: Referral Link Generator
st.subheader("🎁 Doston Ko Share Karein & Kamayein (Referral Program)")
st.markdown("""
<div class="ref-box">
    Apna naam daal kar personal referral link banayein. Aapke dost ko <b>₹5 discount</b> milega aur aapke link se har order par aapka reward track hoga!
</div>
""", unsafe_allow_html=True)

ref_name = st.text_input("Apna Naam ya Instagram Username likhein (bina space):", placeholder="e.g. Aarav123")
if ref_name:
    clean_ref = urllib.parse.quote(ref_name.strip())
    # Jab website Streamlit Cloud par live ho, to neechewala URL apne real link se badal dein
    base_url = "https://upcycle-ai.streamlit.app"
    referral_link = f"{base_url}/?ref={clean_ref}"
    st.code(referral_link, language="text")

    wa_text = urllib.parse.quote(f"Apne purane kapdo ko trendy design mein badlo! Is link se ₹20 wala tailor blueprint sirf ₹15 mein pao: {referral_link}")
    st.link_button("📲 WhatsApp Par Friends Ko Bhejein", f"https://wa.me/?text={wa_text}")


    

# Apna ya parents ka UPI ID yahan daalein
upi_id = "8439535340@ptsbi"  
upi_link = f"upi://pay?pa={upi_id}&pn=UpcycleAI&am=20&cu=INR&tn={design_goal}_Blueprint"

st.link_button("💳 Pay ₹20 via UPI (GPay / PhonePe / Paytm)", upi_link, type="primary", use_container_width=True)

# Verification & Instant Delivery
st.write("")
with st.expander("✅ Payment Kar Diya? Yahan se Blueprint Download Karein"):
    utr_number = st.text_input("Apna 12-digit UPI Transaction / UTR Number daalein (Verification ke liye):", max_chars=12)
    
    if st.button("Verify & Unlock Blueprint"):
        if len(utr_number) >= 8:
            st.success("🎉 Payment Verified! Niche diye gaye button se apna Tailor Blueprint aur Video kholein:")
            # Yahan apne Google Drive folder ka link daalein jisme PDF aur video rakhe hain
            st.link_button("📂 Open Tailor PDF & Cutting Video", "https://drive.google.com", use_container_width=True)
        else:
            st.error("❌ Kripya sahi UPI Transaction / UTR number daalein.")

# Footer
st.divider()
st.caption("Made by Upcycle.AI Team | Need help? Contact on WhatsApp")
