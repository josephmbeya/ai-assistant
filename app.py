import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv
import requests
from bs4 import BeautifulSoup
import re

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# Function to clean text
def clean_text(text):
    # Remove extra whitespace and newlines
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

# Function to extract article text from URL
def extract_article_text(url):
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        # Extract text from paragraphs, headers, and list items
        text_elements = soup.find_all(['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li'])
        text = ' '.join([element.get_text() for element in text_elements])
        
        return clean_text(text)
    except Exception as e:
        raise Exception(f"Failed to extract text from URL: {str(e)}")

# Function to summarize articles
def summarize_article(url):
    try:
        if not url:
            return "Please enter a valid URL."
        
        # Extract article text
        article_text = extract_article_text(url)
        
        if len(article_text) < 100:
            return "The article appears to be too short or couldn't be extracted properly."
        
        # Truncate if too long (to avoid token limits)
        if len(article_text) > 10000:
            article_text = article_text[:10000] + "..."
        
        prompt = f"Please provide a concise summary of the following article:\n\n{article_text}"
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes articles clearly and concisely."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"

# Function to answer FAQs
def answer_question(question):
    try:
        if not question:
            return "Please enter a question."
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that provides clear, accurate answers to questions."},
                {"role": "user", "content": question}
            ],
            max_tokens=200,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"

# Function to summarize text directly
def summarize_text(text):
    try:
        if not text:
            return "Please enter some text to summarize."
        
        if len(text) < 50:
            return "The text is too short to summarize meaningfully."
        
        # Truncate if too long
        if len(text) > 10000:
            text = text[:10000] + "..."
        
        prompt = f"Please provide a concise summary of the following text:\n\n{text}"
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes text clearly and concisely."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"

# Configure Streamlit page
st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# Main UI
st.title("🤖 AI Assistant")
st.markdown("Welcome to your AI-powered assistant for article summarization and question answering!")

# Check if API key is configured
if not os.getenv("OPENAI_API_KEY"):
    st.error("⚠️ OpenAI API key not found! Please create a `.env` file with your API key.")
    st.info("Copy `.env.example` to `.env` and add your OpenAI API key.")
    st.stop()

# Create tabs
tab1, tab2, tab3 = st.tabs(["📄 Article Summarizer", "💬 Q&A Assistant", "📝 Text Summarizer"])

with tab1:
    st.header("Article Summarizer")
    st.markdown("Enter a URL to get a concise summary of the article.")
    
    article_url = st.text_input(
        "Article URL:", 
        placeholder="https://example.com/article",
        help="Enter a valid URL to an article you want to summarize"
    )
    
    if st.button("📄 Summarize Article", type="primary"):
        if article_url:
            with st.spinner("Extracting and summarizing article..."):
                summary = summarize_article(article_url)
            
            st.subheader("Summary:")
            st.write(summary)
        else:
            st.warning("Please enter a URL first.")

with tab2:
    st.header("Q&A Assistant")
    st.markdown("Ask any question and get an AI-powered answer.")
    
    question = st.text_input(
        "Your Question:", 
        placeholder="What is artificial intelligence?",
        help="Ask any question you'd like answered"
    )
    
    if st.button("💬 Get Answer", type="primary"):
        if question:
            with st.spinner("Thinking..."):
                answer = answer_question(question)
            
            st.subheader("Answer:")
            st.write(answer)
        else:
            st.warning("Please enter a question first.")

with tab3:
    st.header("Text Summarizer")
    st.markdown("Paste any text to get a concise summary.")
    
    text_input = st.text_area(
        "Text to Summarize:",
        height=200,
        placeholder="Paste your text here...",
        help="Enter or paste the text you want to summarize"
    )
    
    if st.button("📝 Summarize Text", type="primary"):
        if text_input:
            with st.spinner("Summarizing text..."):
                summary = summarize_text(text_input)
            
            st.subheader("Summary:")
            st.write(summary)
        else:
            st.warning("Please enter some text first.")

# Sidebar with information
with st.sidebar:
    st.header("ℹ️ About")
    st.info(
        "This AI Assistant helps you:\n\n"
        "📄 Summarize articles from URLs\n"
        "💬 Answer questions\n"
        "📝 Summarize text\n\n"
        "Powered by OpenAI GPT-3.5-turbo"
    )
    
    st.header("🛠️ Setup")
    st.markdown(
        "1. Install dependencies: `pip install -r requirements.txt`\n"
        "2. Copy `.env.example` to `.env`\n"
        "3. Add your OpenAI API key to `.env`\n"
        "4. Run: `streamlit run app.py`"
    )
