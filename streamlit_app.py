import streamlit as st

# 네비게이션
page = st.sidebar.radio("Menu", ["Home", "About Me"])

if page == "Home":
    st.title("🎈 My new app")
    st.write(
        "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
    )

elif page == "About Me":
    st.title("👋 About Me")
    
    # 프로필 섹션
    col1, col2 = st.columns([1, 2])
    with col1:
        st.image("https://via.placeholder.com/200", caption="Profile Picture")
    
    with col2:
        st.subheader("이름")
        st.write("한 줄 소개")
        st.write("📧 Email: your.email@example.com")
        st.write("🔗 GitHub: github.com/yourprofile")
    
    st.divider()
    
    # 소개 섹션
    st.subheader("👨‍💼 About")
    st.write(
        """
        자신에 대해 좀 더 자세히 소개하는 부분입니다.
        여러 줄로 작성할 수 있습니다.
        """
    )
    
    st.divider()
    
    # 기술/경험 섹션
    st.subheader("💻 Skills")
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Programming Languages**")
        st.write("- Python")
        st.write("- JavaScript")
    
    with col2:
        st.write("**Tools & Frameworks**")
        st.write("- Streamlit")
        st.write("- React")
    
    st.divider()
    
    # 경력/프로젝트 섹션
    st.subheader("📚 Experience")
    st.write("**Company Name** | 2023 - Present")
    st.write("직책 및 주요 업무 설명")
