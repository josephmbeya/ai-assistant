# AI Assistant 🤖

A simple yet powerful AI-powered assistant built with Python and Streamlit that can summarize articles and answer questions using OpenAI's GPT models.

## Features

- **📄 Article Summarizer**: Extract and summarize articles from any URL
- **💬 Q&A Assistant**: Get AI-powered answers to your questions
- **📝 Text Summarizer**: Summarize any text you paste directly
- **🎨 Clean UI**: Modern, tabbed interface with Streamlit
- **⚡ Fast**: Optimized text extraction and processing

## Requirements

- Python 3.7+
- OpenAI API key
- Internet connection for article summarization

## Installation

1. **Clone or download this project**
   ```bash
   git clone <your-repo-url>
   cd ai-assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   # Copy the example file
   cp .env.example .env
   
   # Edit .env and add your OpenAI API key
   # OPENAI_API_KEY=your_actual_api_key_here
   ```

4. **Get an OpenAI API Key**
   - Go to [OpenAI API Keys](https://platform.openai.com/api-keys)
   - Create a new API key
   - Copy it to your `.env` file

## Usage

1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to that URL manually

3. **Use the features**:
   - **Article Summarizer**: Paste any article URL and get a concise summary
   - **Q&A Assistant**: Ask any question and get an AI-powered answer
   - **Text Summarizer**: Paste text directly for summarization

## Project Structure

```
ai-assistant/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example       # Environment variables template
├── .env              # Your actual environment variables (create this)
└── README.md         # This file
```

## Features in Detail

### Article Summarizer
- Extracts text content from web articles
- Handles various website formats
- Provides concise, readable summaries
- Error handling for inaccessible URLs

### Q&A Assistant
- Answers questions on any topic
- Uses GPT-3.5-turbo for accurate responses
- Maintains conversation context
- Customizable response length

### Text Summarizer
- Direct text input summarization
- Handles long documents (up to 10,000 characters)
- Clean text processing
- Maintains key information

## Configuration

### Environment Variables
- `OPENAI_API_KEY`: Your OpenAI API key (required)

### Customization
You can modify the following in `app.py`:
- Model selection (currently using `gpt-3.5-turbo`)
- Token limits for responses
- Temperature settings for creativity
- UI layout and styling

## Error Handling

The application includes comprehensive error handling for:
- Missing API keys
- Network connectivity issues
- Invalid URLs
- API rate limits
- Text extraction failures

## Dependencies

- `streamlit`: Web interface framework
- `openai`: OpenAI API client
- `python-dotenv`: Environment variable management
- `requests`: HTTP requests for web scraping
- `beautifulsoup4`: HTML parsing for article extraction

## Tips for Best Results

1. **Article URLs**: Use direct article URLs, not homepage or category pages
2. **Questions**: Be specific and clear in your questions
3. **Text Input**: For best summarization, provide text with at least a few paragraphs
4. **API Usage**: Monitor your OpenAI API usage to avoid unexpected charges

## Troubleshooting

### Common Issues

1. **"OpenAI API key not found"**
   - Make sure you've created a `.env` file
   - Check that your API key is correctly set in the `.env` file
   - Ensure the `.env` file is in the same directory as `app.py`

2. **"Failed to extract text from URL"**
   - Check if the URL is accessible
   - Some websites block automated requests
   - Try a different article URL

3. **Slow responses**
   - This is normal for AI processing
   - Longer articles take more time to process
   - Check your internet connection

4. **Installation issues**
   - Make sure you're using Python 3.7+
   - Try creating a virtual environment:
     ```bash
     python -m venv ai-assistant-env
     # On Windows:
     ai-assistant-env\Scripts\activate
     # On macOS/Linux:
     source ai-assistant-env/bin/activate
     pip install -r requirements.txt
     ```

## Contributing

Feel free to contribute to this project by:
- Adding new features
- Improving error handling
- Enhancing the UI
- Adding more AI model options
- Improving documentation

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Review the OpenAI API documentation
3. Check Streamlit documentation for UI issues

---

**Happy AI-assisted reading and learning! 🚀**
