# Generative AI Tool for Astronomy Sky Simulation

A modern web application that uses Google Gemini AI to generate detailed astronomy sky simulations based on user prompts.

## Features

- 🌌 AI-powered sky simulation descriptions
- 🎨 **NEW: AI image generation prompts for astronomy scenes**
- 🖼️ **Integration with popular AI art tools (Midjourney, DALL-E, etc.)**
- 🎨 Modern, professional UI with space-themed design
- 🚀 Real-time generation without page reload
- 📱 Responsive design for all devices
- ⭐ Educational astronomy content
- 🔍 Detailed celestial object information
- 📋 One-click copy for image prompts

## Project Structure

```
Generative AI tool for astronomy sky simulation/
├── app.py                 # Flask backend server
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/
│   └── index.html        # Main HTML template
└── static/
    └── style.css         # CSS styling
```

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Install Dependencies
Open Command Prompt or PowerShell in the project directory and run:

```powershell
pip install -r requirements.txt
```

### Step 2: Run the Application
Start the Flask server:

```powershell
python app.py
```

### Step 3: Access the Application
Open your web browser and navigate to:
```
http://localhost:5000
```

## Usage

1. **Enter a Prompt**: Type your astronomy-related prompt in the text area
   - Examples: 
     - "Show me a starry night with Mars visible"
     - "Describe the winter sky with Orion constellation"
     - "What would I see looking at Jupiter through a telescope?"

2. **Generate Sky**: Click the "Generate Sky" button

3. **View Results**: The AI will generate a detailed astronomy description with:
   - Visible celestial objects
   - Scientific information
   - Observation details
   - Educational content

## API Endpoints

- `GET /` - Main application page
- `POST /generate` - Generate sky simulation
- `GET /health` - Health check endpoint

## Technologies Used

- **Backend**: Flask (Python)
- **AI**: Google Gemini Pro API
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with modern design
- **Fonts**: Google Fonts (Orbitron, Space Mono)

## Features Highlights

### Professional UI
- Space-themed gradient background
- Animated title with gradient text
- Glassmorphism design elements
- Smooth transitions and hover effects
- Responsive design for mobile and desktop

### AI Integration
- Google Gemini Pro for advanced text generation
- Astronomy-focused prompts for accurate content
- Error handling and loading states
- Structured output formatting

### User Experience
- Real-time generation without page reload
- Example prompts for inspiration
- Clear error messages
- Smooth animations and transitions

## Troubleshooting

### Common Issues

1. **Module not found errors**:
   ```powershell
   pip install --upgrade -r requirements.txt
   ```

2. **Port already in use**:
   - Change the port in `app.py` (line with `app.run(port=5000)`)
   - Or kill the process using port 5000

3. **API errors**:
   - Check your internet connection
   - Verify the Gemini API key is correct

## License

This project is created for educational and demonstration purposes.

## Contributing

Feel free to submit issues and enhancement requests!

---

**Created with ❤️ for astronomy enthusiasts**
