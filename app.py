import streamlit as st

# --- Netflix-style background and font CSS ---
st.markdown("""
<style>
body {
  background: linear-gradient(135deg, #1a001a 0%, #820000 100%);
}
.stApp {
  background: rgba(20, 0, 18, 0.4);
  border-radius: 16px;
  padding: 32px;
}
nav {
  background: #181818; padding:12px 0;
  display: flex; justify-content: space-around;
  border-radius: 10px; margin-bottom: 18px;
}
nav a {
  color: #fff; text-decoration: none; font-weight: bold; margin: 0 12px;
  font-size: 16px;
}
.logo { color: #e50914; font-size: 28px; letter-spacing: 2px; }
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600&display=swap');
html, body, [class*="css"]  {
  font-family: 'Montserrat', sans-serif;
  color: #fff;
}
</style>
""", unsafe_allow_html=True)

# --- Navigation bar ---
st.markdown("""
<nav>
  <span class="logo">MOVIE MANIA</span>
  <a href="/">HOME</a>
  <a href="/?page=movie">MOVIE</a>
  <a href="/?page=favorite">FAVORITE</a>
  <a href="/?page=community">COMMUNITY</a>
  <a href="/?page=about">ABOUT</a>
</nav>
""", unsafe_allow_html=True)

# --- Login Form Box ---
st.markdown("## Login")
st.write("Enter your account details")
username = st.text_input("Username")
password = st.text_input("Password", type="password")
st.markdown("<a style='color:#e50914;' href='#'>Forget password?</a>", unsafe_allow_html=True)
if st.button("Login"):
    st.success("Login successful! (Demo only)")

# --- Landing Section ---
st.markdown("""
### Choose Your Movie
> Start exploring movies and get recommendations by navigating to the MOVIE page.
""")
