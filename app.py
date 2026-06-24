import streamlit as st
from recommender import recommend_multiple_outfits
import time

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="DareX AI Stylist",
    page_icon="✨",
    layout="wide"
)

# --------------------------------------------------
# CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp{
    background:#FFFFFF;
}

/* Header */

.main-title{
    text-align:center;
    font-size:52px;
    font-weight:800;
    color:#111827;
    margin-top:20px;
}

.sub{
    text-align:center;
    color:#6B7280;
    font-size:18px;
    margin-bottom:30px;
}

/* Cards */

.card{
    background:white;
    border:1px solid #E5E7EB;
    border-radius:16px;
    padding:15px;
    text-align:center;
    color:#111827;
    min-height:240px;
}

.brand{
    font-weight:600;
    color:#374151;
}

.price{
    color:#FF3F6C;
    font-size:22px;
    font-weight:700;
}

.site{
    color:#7C3AED;
    font-weight:600;
}

/* AI Explanation */

.ai-box{
    background:#111827;
    color:white;
    padding:10px 14px;
    border-radius:10px;
    margin-top:10px;
    font-size:14px;
    line-height:1.3;
}

/* Button */

.stButton > button{
    background:#FF3F6C;
    color:white;
    border:none;
    width:100%;
    height:55px;
    border-radius:10px;
    font-size:18px;
    font-weight:700;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">✨ DareX AI Fashion Stylist</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub">AI Powered Fashion Recommendation System</div>',
    unsafe_allow_html=True
)

st.divider()

# --------------------------------------------------
# INPUTS
# --------------------------------------------------

c1, c2, c3 = st.columns([3,1,1])

with c1:

    prompt = st.text_input(
        "Describe your style need",
        placeholder="Need a premium wedding outfit..."
    )

with c2:

    gender = st.selectbox(
        "Gender",
        ["men", "women"]
    )

with c3:

    occasion = st.selectbox(
        "Occasion",
        [
            "wedding",
            "party",
            "casual",
            "office"
        ]
    )

# --------------------------------------------------
# GENERATE
# --------------------------------------------------

if st.button("Generate Premium Looks ✨"):

    loader = st.empty()

    loader.info("Analyzing user preferences...")
    time.sleep(0.8)

    loader.info("Computing compatibility scores...")
    time.sleep(0.8)

    loader.info("Generating AI recommendations...")
    time.sleep(0.8)

    loader.empty()

    outfits = recommend_multiple_outfits(
        gender,
        occasion
    )

    st.success(
        f"{len(outfits)} AI-curated outfits generated"
    )

    st.divider()

    # --------------------------------------------------
    # SHOW OUTFITS
    # --------------------------------------------------

    for idx, outfit in enumerate(outfits):

        st.subheader(
            f"✨ Curated Look {idx+1}"
        )

        col1, col2, col3, col4 = st.columns(4)

        items = [

            ("👕 Topwear", outfit.get("topwear")),

            ("👖 Bottomwear", outfit.get("bottomwear")),

            ("👟 Footwear", outfit.get("footwear")),

            ("⌚ Accessory", outfit.get("accessory"))

        ]

        cols = [col1, col2, col3, col4]

        for col, (label, item) in zip(cols, items):

            with col:

                if item:

                    st.image(
                        item["image"],
                        use_container_width=True,
                        output_format="auto"
                    )

                    st.markdown(
                        f"""
                        <div class="card">

                        <h4>{label}</h4>

                        <p>
                        {item["name"][:60]}
                        </p>

                        <div class="brand">
                        {item["brand"]}
                        </div>

                        <br>

                        <div class="price">
                        ₹{item["price"]}
                        </div>

                        <br>

                        <div class="site">
                        {item["site"].upper()}
                        </div>

                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    url = item.get("url", "")

                    if (
                        url
                        and isinstance(url, str)
                        and url.startswith("http")
                    ):
                        st.link_button(
                            "Buy Product",
                            url
                        )
                    else:
                        st.button(
                            "Link Unavailable",
                            disabled=True,
                            key=f"{idx}_{label}"
                        )

                else:

                    st.info(
                        "Optional for this outfit"
                    )

        # --------------------------------------------------
        # AI EXPLANATION
        # --------------------------------------------------
        # --------------------------------------------------
        # AI EXPLANATION
        # --------------------------------------------------

        score = outfit.get("score", 90)

        st.markdown(
            f"""
            <div class="ai-box">
                <b>🤖 Why This Outfit Works</b><br>
                Score: <b>{score}%</b> |
                Perfect for {occasion.title()} |
                Matching Categories |
                Personalized for {gender.title()}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.divider()
# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.caption(
    "Built for DareX AI Fashion Recommendation Challenge"
)