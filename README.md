# 🛡️ Hybrid AI Social Tracker

An advanced AI-powered application for real-time analysis of social media posts, providing comprehensive insights on sentiment, trends, engagement potential, and more. Built with Streamlit, MongoDB Atlas, and Llama 3.2 AI model.

![Hybrid AI Tracker](https://img.shields.io/badge/Status-Active-brightgreen) ![Python](https://img.shields.io/badge/Python-3.8+-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-1.36+-red) ![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-yellow) ![HuggingFace](https://img.shields.io/badge/HuggingFace-API-orange)

[Link of the website](https://hybrid-ai-social-tracker-jwbbupjmtszegsz6sha8bu.streamlit.app/)
## 🌟 Features

- **Real-time AI Analysis**: Powered by Meta's Llama 3.2-1B-Instruct model for comprehensive post analysis
- **Sentiment Detection**: Automatically identifies Positive, Negative, or Neutral sentiment
- **Emotion Recognition**: Detects emotions like Happy, Excited, Sad, Angry, etc.
- **Category Classification**: Categorizes posts into Technology, Business, Entertainment, Sports, etc.
- **Hashtag Suggestions**: Extracts existing hashtags or suggests relevant ones
- **Engagement Prediction**: Assesses High, Medium, or Low engagement potential
- **Trend Scoring**: Rates posts on a 1-10 scale for trend potential
- **Virality Assessment**: Predicts if a post has viral potential
- **Cloud Storage**: All analyses stored securely in MongoDB Atlas
- **Beautiful UI**: Modern glass-morphism design with animated elements
- **Responsive Design**: Works seamlessly on desktop and mobile devices

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Backend**: Python
- **Database**: MongoDB Atlas
- **AI Model**: Llama 3.2-1B-Instruct via Hugging Face API
- **Styling**: Custom CSS with glass-morphism effects
- **Deployment**: Ready for Streamlit Cloud or any Python hosting

## 📋 Prerequisites

- Python 3.8 or higher
- MongoDB Atlas account (free tier available)
- Hugging Face account with API token

## 🚀 Installation

1. **Clone the repository:**
   
```bash
   git clone https://github.com/your-username/hybrid-ai-social-tracker.git
   cd hybrid-ai-social-tracker
   
```

2. **Create a virtual environment:**
   
```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
```

3. **Install dependencies:**
   
```bash
   pip install -r requirements.txt
   
```

4. **Set up environment variables:**
   Create a `.env` file in the root directory:
   
```env
   MONGODB_URI=your_mongodb_atlas_connection_string
   HF_TOKEN=your_huggingface_api_token
   
```

## 🔧 Configuration

### MongoDB Atlas Setup
1. Create a free account at [MongoDB Atlas](https://www.mongodb.com/atlas)
2. Create a new cluster
3. Get your connection string from the "Connect" section
4. Replace `<username>`, `<password>`, and `<database>` in the connection string

### Hugging Face API Setup
1. Create an account at [Hugging Face](https://huggingface.co)
2. Go to Settings > Access Tokens
3. Create a new token with "Read" permissions
4. Copy the token to your `.env` file

## 🎯 Usage

1. **Start the application:**
   
```bash
   streamlit run app.py
   
```

2. **Access the app:**
   Open your browser and go to `http://localhost:8501`

3. **Analyze a post:**
   - Enter your social media content in the text area
   - Click the "🔍 Analyze" button
   - View comprehensive AI insights including sentiment, hashtags, and trend scores

4. **View recent analyses:**
   - Scroll down to see your recent posts and their analysis results
   - All data is automatically saved to MongoDB Atlas

## 📊 Sample Analysis Output

For a post like: *"Just watched Jungkook's new music video #Jungkook #Butter #BTS is amazing! 🎵"*

The AI provides:
- **Sentiment**: Positive
- **Emotion**: Excited
- **Category**: Entertainment
- **Hashtags**: #Jungkook, #Butter, #BTS, #Kpop, #Music
- **Engagement**: High
- **Trend Score**: 8/10
- **Virality**: Yes

## 🖼️ Screenshots

### Main Dashboard
![Dashboard](https://via.placeholder.com/800x400/667eea/ffffff?text=Hybrid+AI+Tracker+Dashboard)

### Analysis Results
![Analysis](https://via.placeholder.com/800x400/764ba2/ffffff?text=AI+Analysis+Results)

### Recent Insights
![Insights](https://via.placeholder.com/800x400/f64f59/ffffff?text=Recent+Analyses)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Meta AI** for the Llama 3.2 model
- **Hugging Face** for the Inference API
- **MongoDB** for Atlas cloud database
- **Streamlit** for the amazing web app framework

## 📞 Support

If you have any questions or issues, please open an issue on GitHub or contact the maintainers.

---

<div align="center">
  <p>🛡️ Hybrid AI Tracker | Powered by Llama 3.2 + MongoDB Atlas</p>
  <p>Made with ❤️ for social media analysts and content creators</p>
</div>
