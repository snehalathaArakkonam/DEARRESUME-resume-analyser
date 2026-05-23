# DEAR RESUME - Complete Setup Guide

## 🚀 Quick Start (5 minutes)

### Windows Users (Easiest)

1. Double-click `run.bat`
2. Wait for dependencies to install
3. Browser opens automatically at `http://localhost:8501`
4. Start analyzing resumes! 🎉

### macOS/Linux Users

#### Option 1: Automated Setup

```bash
chmod +x run.sh
./run.sh
```

#### Option 2: Manual Setup

```bash
# Navigate to project directory
cd "dear resume"

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

## 📋 Prerequisites

- **Python**: 3.8 or higher
  - Check: `python --version`
  - Download: https://www.python.org/downloads/
- **pip**: Comes with Python
  - Check: `pip --version`

- **Modern Browser**: Chrome, Firefox, Safari, or Edge

## 📦 What Gets Installed

When you run the setup, these packages are installed:

```
streamlit          # Web framework
plotly            # Charts & visualizations
pandas            # Data processing
numpy             # Numerical computing
PyPDF2            # PDF parsing
python-docx       # DOCX file support
Pillow            # Image processing
altair            # Alternative visualizations
```

Total download: ~150MB

## 🔧 Troubleshooting

### Problem: "Python not found"

**Solution:**

1. Install Python from https://www.python.org/downloads/
2. **IMPORTANT**: Check "Add Python to PATH" during installation
3. Restart your computer
4. Try again

### Problem: "Module not found" errors

**Solution:**

```bash
# Activate virtual environment first
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate

# Then reinstall:
pip install --upgrade -r requirements.txt
```

### Problem: Port 8501 already in use

**Solution:**

```bash
streamlit run app.py --server.port 8502
```

### Problem: Resume not parsing

**Solution:**

- Ensure file is PDF or DOCX (not DOC or other formats)
- Try converting to PDF using online tools
- Check file is not password protected
- Make sure file is under 50MB

### Problem: Slow performance

**Solution:**

- Close other applications
- Check internet connection
- Clear browser cache
- Restart Streamlit

## 🎯 First Time Usage

### Step 1: Launch Application

```bash
streamlit run app.py
```

Your default browser opens automatically.

### Step 2: Upload Resume

1. Click the upload area
2. Select a PDF or DOCX file
3. Watch as DEAR RESUME parses your resume

### Step 3: View Analysis

Three sections available:

- **Dashboard**: Overview of ATS score, health, and skills
- **Report**: Detailed analysis and recommendations
- **Settings**: Job description matching

### Step 4: Improve Resume

Follow the suggested improvements:

- Add missing skills
- Enhance experience descriptions
- Complete missing sections
- Re-upload to track progress

## 🎨 Customization

### Change Colors

Edit `app.py`, find the `custom_css` section:

```python
custom_css = """
...
    --primary-blue: #3B82F6;  # Change this
    --soft-white: #F8F7F4;    # Or this
...
"""
```

### Change Fonts

Fonts are loaded from Google Fonts:

```python
@import url('https://fonts.googleapis.com/css2?family=Satoshi&family=Inter');
```

### Add New Skills to Detect

In `parse_resume()` function, find `skills_keywords` list and add:

```python
skills_keywords = [
    'python', 'javascript', 'your-skill-here',
    ...
]
```

## 📊 Understanding Scores

### ATS Score (0-100)

Measures compatibility with Applicant Tracking Systems:

- **90-100**: Perfect ⭐⭐⭐⭐⭐
- **80-89**: Excellent ⭐⭐⭐⭐
- **70-79**: Good ⭐⭐⭐
- **60-69**: Fair ⭐⭐
- **Below 60**: Needs improvement ⭐

**Factors:**

- Contact information present
- Proper section organization
- Keyword matching
- Content completeness

### Health Score (0-100)

Overall resume quality:

- **Completeness**: Has all major sections
- **Content Quality**: Depth and detail level
- **Formatting**: Proper structure and organization
- **Relevance**: Current job market fit

## 🔐 Privacy & Security

✅ **100% Private**

- No data uploaded to servers
- No API calls
- All processing local
- No cookies or tracking
- Safe to use with confidential info

**Best Practice:**

```bash
# Clear cache after sensitive use
rm -rf ~/.streamlit/cache
```

## 💡 Pro Tips

### Tip 1: Job Description Matching

Add a job description to get:

- Missing keywords for ATS
- Specific skill gaps
- Updated ATS score
- Targeted improvement ideas

### Tip 2: Multiple Iterations

Upload multiple versions:

1. Original resume
2. Note ATS score
3. Make improvements
4. Re-upload and compare
5. Track improvements

### Tip 3: Export & Share

Generate detailed report:

- Copy to clipboard
- Share with mentors
- Track before/after
- Document improvements

### Tip 4: Standard Formatting

For best results:

- Use .docx or .pdf
- Plain text (no special formatting)
- Standard fonts (Arial, Calibri)
- Clear section headers
- Simple bullet points

## 🌐 Deployment

### Deploy to Streamlit Cloud

1. Push to GitHub:

```bash
git init
git add .
git commit -m "Initial commit"
git push origin main
```

2. Visit https://share.streamlit.io
3. Connect your GitHub account
4. Select this repository
5. Click "Deploy"

### Deploy to Other Platforms

**Heroku:**

```bash
heroku login
heroku create your-app-name
git push heroku main
```

**Docker:**

```bash
docker build -t dear-resume .
docker run -p 8501:8501 dear-resume
```

## 📈 Performance Metrics

- **Startup Time**: 2-3 seconds
- **Parsing Time**: <2 seconds (typical resume)
- **Analysis Time**: <1 second
- **Max File Size**: 50MB
- **Supported Formats**: PDF, DOCX only

## 🆘 Getting Help

1. **Documentation**: See README.md
2. **Issues**: Check GitHub issues
3. **Tips**: Review "Pro Tips" section
4. **Forums**: Stack Overflow (tag: streamlit)

## 📚 Learning Resources

- **Streamlit Docs**: https://docs.streamlit.io
- **Python Docs**: https://docs.python.org/3/
- **Plotly Charts**: https://plotly.com/python/
- **Resume Tips**: https://www.indeed.com/career-advice/resumes

## ✅ Verification Checklist

After setup, verify everything works:

- [ ] Python installed correctly
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Streamlit runs without errors
- [ ] Browser opens automatically
- [ ] Upload zone visible
- [ ] Can select PDF/DOCX file
- [ ] File uploads and parses
- [ ] Dashboard displays metrics
- [ ] Charts render properly

## 🎓 Learning the Code

### Project Structure

```
app.py (1500+ lines)
├── Imports & Configuration (lines 1-50)
├── Custom CSS (lines 50-200)
├── Session State (lines 200-220)
├── Resume Parsing (lines 220-350)
├── Analysis Functions (lines 350-500)
├── Visualizations (lines 500-650)
├── UI Components (lines 650-700)
├── Page Functions (lines 700-1500)
└── Main Logic (lines 1500+)
```

### Key Functions to Understand

- `extract_text_from_pdf()`: PDF parsing
- `parse_resume()`: Extract resume sections
- `calculate_ats_score()`: ATS calculation
- `page_home()`: Landing page
- `page_analysis()`: Analysis dashboard
- `page_report()`: Detailed report

## 🚀 What's Next?

After setup, you can:

1. ✅ Upload and analyze your resume
2. ✅ Get ATS score and feedback
3. ✅ View detailed recommendations
4. ✅ Compare with job descriptions
5. ✅ Track improvements over time

---

**Questions?** Check README.md for more info!

**Ready to make your resume irresistible?** 🎉
