

## 📖 Project Overview
This project is a simple yet powerful **Streamlit web application** that matches resumes to job opportunities based on keyword similarity using **OpenAI embeddings**.  

- **How it works:** It converts keywords from resumes and jobs into vector embeddings, then computes the Euclidean distance to find the best matches.  
- **Goal:** Assist HR professionans or job seekers in quickly identifying top candidates.  
- **Key Features:**  
  - Browse and select jobs from a sidebar list.  
  - View job descriptions and keywords.  
  - Display the top 3 matching resumes with similarity scores (lower score = better match!).  

The app runs on sample data (10 jobs and 10 resumes), but you can easily swap in your own datasets.

## 🛠️ Technologies Used
This project leverages modern Python tools for rapid development and AI-powered matching:

| Technology | Purpose | Version |
|------------|---------|---------|
| **Python** | Core language | 3.8+ |
| **Streamlit** | Web UI framework | Latest |
| **OpenAI API** | Embeddings for semantic similarity | `text-embedding-3-small` model |
| **NumPy** | Numerical computations (e.g., vector averaging) | Latest |
| **SciPy** | Distance metrics (Euclidean distance) | Latest |
| **JSON** | Data storage for jobs and resumes | Built-in |

No external databases or heavy ML frameworks are required—keeping it lightweight and easy to run locally!

## 🚀 Prerequisites
Before running the app, ensure you have:  
- **Python 3.8+** installed.  
- Required libraries:  
  ```
  pip install streamlit openai numpy scipy python-dotenv
  ```  
- An **OpenAI API key** (or compatible service like Metis AI) for generating embeddings.

## 🏗️ Installation & Setup
1. **Clone the Repository:**  
   ```
   git clone <your-repo-url>
   cd matcher_app
   ```

2. **Configure API Key:**  
   - Create a `.env` file in the project root with your credentials:  
     ```
     API_KEY=your_openai_or_metis_api_key_here
     API_BASE=https://api.openai.com/v1  # Or https://api.metisai.ir/openai/v1 for Metis
     ```  
   - **Security Note:** Never commit `.env` to GitHub! (See the section below for details.)

3. **Load Sample Data:**  
   - Review `job_opportunities.json` and `resumes.json`. Each contains a JSON array of entries with fields: `id`, `title`, `text`, and `key_words`.  
   - Add your own data as needed.

4. **Run the App:**  
   ```
   streamlit run matcher_app.py
   ```  
   - The app will open in your browser (usually at `http://localhost:8501`).  
   - Select a job from the sidebar and explore matches!

## 📁 Project Structure
```
matcher_app/
├── .env                  # API credentials (gitignore this!)
├── matcher_app.py        # Main Streamlit app logic
├── job_opportunities.json # Sample job data
├── resumes.json          # Sample resume data
└── README.md             # You're reading it! 📖
```

## 💡 Usage Guide
1. Launch the app via Streamlit.  
2. In the sidebar, click a job button (e.g., "Neurosurgeon").  
3. View the job's description and keywords on the main page.  
4. Scroll down to see the **Top 3 Matched Resumes** with scores.  

**Example Output:**  
- 1. **Neurosurgeon** – Similarity Score: 0.12  
- 2. **Civil Engineer** – Similarity Score: 0.45  

If no matches appear, check the console for embedding errors (often API-related).

## 🔒 Managing API Keys for GitHub
When pushing to GitHub:  
1. **Add `.env` to `.gitignore`:**  
   Create or edit `.gitignore` in the root and add:  
   ```
   .env
   ```  
   This prevents accidental exposure of your API key.

2. **Provide a Template:**  
   Share the sample `.env` format in this README (as shown above), but use placeholders—not real keys.

3. **Post-Clone Setup:**  
   Users must create their own `.env` file with a valid API key to run the app.

**Why?** API keys are like passwords—leaking them can lead to unauthorized usage or unexpected costs! 🔐

## ⚙️ Customization Ideas
- **Embedding Model:** Switch to `text-embedding-3-large` in `matcher_app.py` for higher accuracy.  
- **Data Sources:** Replace JSON files with a database (e.g., SQLite) for scalability.  
- **Enhancements:** Add cosine similarity, custom UI themes, or export matches to CSV.  
- **Pro Tip:** Integrate more advanced NLP with Hugging Face if you expand beyond OpenAI.

## 🐛 Troubleshooting
- **Embedding Errors:** Verify your API key and base URL. Test with a simple curl request.  
- **No Matches Found:** Ensure embeddings are generated—check console logs for API issues.  
- **Streamlit Won't Start:** Run `pip install --upgrade streamlit` and retry.  
- **High Scores (Poor Matches):** Tweak keywords or use a different distance metric.

For bugs, open an [Issue](https://github.com/your-username/matcher_app/issues) on GitHub!

## 👥 Authors & Credits
- Built by [Your Name] – With ❤️ for simplifying HR workflows!  

Special thanks to:  
- Streamlit team for the awesome UI framework.  
- OpenAI for powerful embeddings.

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.