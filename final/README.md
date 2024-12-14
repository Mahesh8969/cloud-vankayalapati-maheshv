
# Restaurant Recommendation Application

A web application that provides restaurant recommendations based on location, cuisine preference, and travel time constraints. The application integrates with Yelp API for restaurant data, Google Maps API for location services, and ChatGPT for enhanced recommendations.

## Features
- Location-based restaurant search
- Google Maps location autocomplete
- Current location detection
- Travel time calculation
- Yelp restaurant ratings and reviews
- AI-enhanced recommendations using ChatGPT
- Responsive design

## Prerequisites
- Python 3.8+
- Flask
- Node.js (for development)
- Docker (for deployment)
- Google Cloud SDK
- API Keys:
  - Google Maps API
  - Yelp API
  - OpenAI API

## Local Development Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd restaurant-recommender
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # For Unix/macOS
.\venv\Scripts\activate   # For Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_google_api_key
YELP_API_KEY=your_yelp_api_key
OPENAI_API_KEY=your_openai_api_key
```

5. Run the application:
```bash
python app.py
```

The application will be available at `http://localhost:4000`

## Docker Deployment

1. Build Docker image:
```bash
docker build -t restaurant-recommender .
```

2. Run container locally:
```bash
docker run -p 4000:4000 --env-file .env restaurant-recommender
```

## Google Cloud Deployment

### Setup Google Cloud Project

1. Install Google Cloud SDK and initialize:
```bash
gcloud init
gcloud auth configure-docker
```

2. Set project ID:
```bash
export PROJECT_ID=your-project-id
gcloud config set project $PROJECT_ID
```

### Deploy to Artifact Registry

1. Create Artifact Registry repository:
```bash
gcloud artifacts repositories create restaurant-recommender \
    --repository-format=docker \
    --location=your-region \
    --description="Restaurant Recommender Application"
```

2. Tag and push Docker image:
```bash
docker tag restaurant-recommender:latest \
    your-region-docker.pkg.dev/$PROJECT_ID/restaurant-recommender/app:latest

docker push your-region-docker.pkg.dev/$PROJECT_ID/restaurant-recommender/app:latest
```

### Deploy to Cloud Run

1. Deploy to Cloud Run:
```bash
gcloud run deploy restaurant-recommender \
    --image your-region-docker.pkg.dev/$PROJECT_ID/restaurant-recommender/app:latest \
    --platform managed \
    --region your-region \
    --allow-unauthenticated \
    --set-env-vars "GOOGLE_API_KEY=your_key,YELP_API_KEY=your_key,OPENAI_API_KEY=your_key"
```

2. Get the service URL:
```bash
gcloud run services describe restaurant-recommender \
    --platform managed \
    --region your-region \
    --format 'value(status.url)'
```

## Project Structure
```
restaurant-recommender/
├── app.py                 # Main Flask application
├── api/
│   ├── __init__.py
│   ├── chatgpt_service.py # ChatGPT integration
│   ├── google_service.py  # Google Maps integration
│   └── yelp_service.py    # Yelp API integration
├── static/
│   ├── script.js         # Frontend JavaScript
│   └── style.css         # CSS styles
├── templates/
│   └── index.html        # Main HTML template
├── Dockerfile
├── requirements.txt
└── README.md
```

## Additional Configuration

### Dockerfile
```dockerfile
FROM python:3.8-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 4000

CMD ["python", "app.py"]
```

### requirements.txt
```
flask
python-dotenv
requests
openai
```

## Environment Variables
- `GOOGLE_API_KEY`: Google Maps API key
- `YELP_API_KEY`: Yelp API key
- `OPENAI_API_KEY`: OpenAI API key

## Security Considerations
- Store API keys securely using environment variables
- Use Cloud Run's built-in secret management
- Enable HTTPS
- Implement rate limiting
- Use appropriate CORS settings

## Troubleshooting
1. If Google Maps fails to load:
   - Check if API key is properly set
   - Verify billing is enabled for Google Cloud project

2. If location services don't work:
   - Enable location services in browser
   - Check browser console for errors

3. If deployment fails:
   - Verify Google Cloud credentials
   - Check Docker build logs
   - Verify environment variables are properly set

## Contributing
[Add contribution guidelines if applicable]

## License
[Add license information]