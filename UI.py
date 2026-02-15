import streamlit as st
import Preprocessor, Helper
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="WhatsApp Chat Analyzer",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.main {
    background: linear-gradient(135deg, #0f172a, #111827);
}

.big-title {
    font-size: 40px;
    font-weight: 700;
    text-align: center;
    color: white;
    margin-bottom: 30px;
}

.card {
    background: rgba(255,255,255,0.05);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    color: white;
    transition: 0.3s;
    border: 1px solid rgba(255,255,255,0.1);
}

.card:hover {
    transform: translateY(-8px);
    box-shadow: 0px 10px 30px rgba(0,0,0,0.5);
}

.card-title {
    font-size: 18px;
    color: #9ca3af;
}

.card-value {
    font-size: 32px;
    font-weight: bold;
    margin-top: 10px;
}

.section-title {
    font-size: 28px;
    font-weight: 600;
    margin-top: 40px;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("📱 WhatsApp Chat Analyzer")
uploaded_file = st.sidebar.file_uploader("Choose a file")

if uploaded_file is not None:

    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")

    df = Preprocessor.preprocess(data)

    user_list = df['user'].unique().tolist()
    if 'group_notification' in user_list:
        user_list.remove('group_notification')

    user_list.sort()
    user_list.insert(0, "Overall")

    selected_user = st.sidebar.selectbox("Show analysis wrt", user_list)

    if st.sidebar.button("Show Analysis"):

        num_messages, words, num_media_msg, num_links = Helper.fetch_stats(selected_user, df)

        # ---------------- TITLE ----------------
        st.markdown('<div class="big-title">📊 WhatsApp Analytics Dashboard</div>', unsafe_allow_html=True)

        # ---------------- METRIC CARDS ----------------
        col1, col2, col3, col4 = st.columns(4)

        col1.markdown(f"""
        <div class="card">
            <div class="card-title">Total Messages</div>
            <div class="card-value">{num_messages}</div>
        </div>
        """, unsafe_allow_html=True)

        col2.markdown(f"""
        <div class="card">
            <div class="card-title">Total Words</div>
            <div class="card-value">{words}</div>
        </div>
        """, unsafe_allow_html=True)

        col3.markdown(f"""
        <div class="card">
            <div class="card-title">Media Shared</div>
            <div class="card-value">{num_media_msg}</div>
        </div>
        """, unsafe_allow_html=True)

        col4.markdown(f"""
        <div class="card">
            <div class="card-title">Links Shared</div>
            <div class="card-value">{num_links}</div>
        </div>
        """, unsafe_allow_html=True)

        # ---------------- MONTHLY TIMELINE ----------------
        st.markdown('<div class="section-title">📈 Monthly Timeline</div>', unsafe_allow_html=True)

        timeline = Helper.monthly_timeline(selected_user, df)

        fig, ax = plt.subplots(figsize=(10,4))
        ax.plot(timeline['time'], timeline['message'], linewidth=2)
        plt.xticks(rotation=45)
        st.pyplot(fig)

        # ---------------- MOST BUSY USERS ----------------
        if selected_user == "Overall":
            st.markdown('<div class="section-title">👥 Most Busy Users</div>', unsafe_allow_html=True)

            x, new_df = Helper.most_busy_user(df)
            col1, col2 = st.columns(2)

            with col1:
                fig, ax = plt.subplots(figsize=(6,4))
                ax.bar(x.index, x.values, color="red")
                plt.xticks(rotation=45)
                st.pyplot(fig)

            with col2:
                st.dataframe(new_df)

        # ---------------- WORDCLOUD ----------------
        st.markdown('<div class="section-title">☁ Word Cloud</div>', unsafe_allow_html=True)

        df_wc = Helper.create_wordcloud(selected_user, df)
        fig, ax = plt.subplots(figsize=(8,4))
        ax.imshow(df_wc)
        ax.axis("off")
        st.pyplot(fig)

        # ---------------- MOST COMMON WORDS ----------------
        st.markdown('<div class="section-title">📝 Most Common Words</div>', unsafe_allow_html=True)

        most_common_df = Helper.most_common_words(selected_user, df)

        fig, ax = plt.subplots(figsize=(8,4))
        ax.barh(most_common_df[0], most_common_df[1])
        plt.xticks(rotation=45)
        st.pyplot(fig)

        st.dataframe(most_common_df)

        # ---------------- EMOJI ANALYSIS ----------------
        st.markdown('<div class="section-title">😀 Emoji Analysis</div>', unsafe_allow_html=True)

        emoji_df = Helper.emoji_helper(selected_user, df)

        col1, col2 = st.columns(2)

        with col1:
            st.dataframe(emoji_df)

        with col2:
            fig, ax = plt.subplots(figsize=(6,4))
            ax.pie(
                emoji_df['count'].head(),
                labels=emoji_df['emoji'].head(),
                autopct="%0.2f%%"
            )
            st.pyplot(fig)

        # ---------------- ACTIVITY MAP ----------------
        st.markdown('<div class="section-title">📅 Activity Map</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            busy_day = Helper.week_activity_map(selected_user, df)
            fig, ax = plt.subplots(figsize=(6,4))
            ax.bar(busy_day.index, busy_day.values)
            plt.xticks(rotation=45)
            st.pyplot(fig)

        with col2:
            busy_month = Helper.month_activity_map(selected_user, df)
            fig, ax = plt.subplots(figsize=(6,4))
            ax.bar(busy_month.index, busy_month.values, color="orange")
            plt.xticks(rotation=45)
            st.pyplot(fig)

        # ---------------- HEATMAP ----------------
        st.markdown('<div class="section-title">🔥 Weekly Activity Heatmap</div>', unsafe_allow_html=True)

        user_heatmap = Helper.activity_heatmap(selected_user, df)

        col1, col2, col3 = st.columns([1,4,1])

        with col2:
            fig, ax = plt.subplots(figsize=(10,6))
            sns.heatmap(user_heatmap, ax=ax)
            st.pyplot(fig)

        # ---------------- FOOTER ----------------
        st.markdown("---")
        st.markdown(
            "<center style='color:gray;'>Built with ❤️ using Python, Pandas & Streamlit</center>",
            unsafe_allow_html=True
        )
