import streamlit as st
import Preprocessor,Helper
import matplotlib.pyplot as plt
import seaborn as sns


st.sidebar.title("Whatsapp Chat Analyzer")

uploaded_file = st.sidebar.file_uploader("Choose a file")

if uploaded_file is not None:

    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")

    df = Preprocessor.preprocess(data)

    # st.dataframe(df)

    # Fetch unique users
    user_list = df['user'].unique().tolist()
    user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0,"Overall")


    selected_user=st.sidebar.selectbox("Show analysis wrt",user_list)

    if st.sidebar.button("Show Analysis"):
        
        num_messages,words,num_media_msg,num_links = Helper.fetch_stats(selected_user,df)
        st.title("Top Statistics")
        col1,col2,col3,col4=st.columns(4)

        with col1:
            st.header("Total Messages")
            st.title(num_messages)
        with col2:
            st.header("Total Words")
            st.title(words)

        with col3:
            st.header("Media Shared")
            st.title(num_media_msg)

        with col4:
            st.header("Links Shared")
            st.title(num_links)

        #Timeline

        timeline=Helper.monthly_timeline(selected_user,df)
        fig,ax=plt.subplots(figsize=(8,4))
        ax.plot(timeline['time'],timeline['message'],color='green')
        plt.xticks(rotation='vertical')
        st.pyplot(fig) 


        #FInding Most Busy Users 
        if selected_user =='Overall':
            st.title("Most Busy Users")
            x,new_df= Helper.most_busy_user(df)
            fig,ax=plt.subplots() 
         
            col1,col2=st.columns(2)

            with col1:
                ax.bar(x.index,x.values,color='red')
                plt.xticks(rotation='vertical')
                st.pyplot(fig)

            with col2:
                st.dataframe(new_df)
        #WordCloud
        st.title("WordCloud")
        df_wc=Helper.create_wordcloud(selected_user,df)
        fig,ax =plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)

        #Most common words 
        most_common_df=Helper.most_common_words(selected_user,df)

        fig,ax=plt.subplots()
        ax.barh(most_common_df[0],most_common_df[1])
        plt.xticks(rotation='vertical')

        st.title("Most common words")
        st.pyplot(fig)
        st.dataframe(most_common_df)

       #Emoji Analysis

        emoji_df=Helper.emoji_helper(selected_user,df)
        st.title("Emoji Analysis")

        col1,col2=st.columns(2)

        with col1:
            st.dataframe(emoji_df)
        with col2:
            fig,ax=plt.subplots(figsize=(8,4))
            fig, ax = plt.subplots(figsize=(8,4))

            ax.pie(
                emoji_df['count'].head(),
                labels=emoji_df['emoji'].head(),
                autopct="%0.2f%%"
            )

            st.pyplot(fig)

        st.title('Activity Map')
        col1,col2 =st.columns(2)

        with col1:
            st.header("Most busy day")
            busy_day = Helper.week_activity_map(selected_user,df)
            fig,ax=plt.subplots(figsize=(6,4))
            ax.bar(busy_day.index,busy_day.values)
            plt.xticks(rotation='vertical')
            st.pyplot(fig)
        with col2:
            st.header("Most busy Month")
            busy_month = Helper.month_activity_map(selected_user, df)
            fig,ax=plt.subplots(figsize=(6,4))
            ax.bar(busy_month.index, busy_month.values, color='orange')
            plt.xticks(rotation='vertical')
            st.pyplot(fig)

        fig,ax=plt.subplots(figsize=(6,4))

    st.header("Activity Heatmap")

    user_heatmap = Helper.activity_heatmap(selected_user, df)

    fig, ax = plt.subplots(figsize=(8,4))
    sns.heatmap(user_heatmap, ax=ax)

    st.pyplot(fig)
