# AI Resume Screening & Job Matching System

A production-ready full-stack application that leverages Artificial Intelligence to screen resumes against job descriptions, calculate match percentages, and extract actionable insights.

## Features
- **User Authentication**: Secure JWT-based Login and Signup system.
- **PDF Resume Parsing**: Extracts raw text securely and efficiently from uploaded PDF files.
- **Semantic Matching**: Uses NLP and Sentence Transformers (`all-MiniLM-L6-v2`) to calculate precise cosine similarity between candidates and job descriptions.
- **Skill Extraction**: Identifies matching and missing skills instantly.
- **Actionable Insights**: Generates candidate summaries, recommendations, and custom interview questions.
- **Personalized History Tracking**: Saves previous analysis runs to a database for future reference, tied securely to the authenticated user.
- **Responsive Dashboard**: Beautiful, mobile-friendly React UI using Tailwind CSS.

---

## 🔄 Pipeline of the Project

The application follows a streamlined data pipeline from user authentication through Machine Learning analysis:

### 1. Authentication Pipeline
1. **User Registration / Login**: The user provides credentials (email/password) on the React frontend.
2. **Backend Verification**: FastAPI hashes/verifies the password using `bcrypt`.
3. **JWT Generation**: Upon successful authentication, the backend generates a JSON Web Token (JWT) and returns it.
4. **Session State**: The frontend stores this token and attaches it (`Authorization: Bearer <token>`) to all subsequent API calls.

### 2. Resume Processing Pipeline
1. **Data Ingestion**: An authenticated user uploads a PDF resume and pastes a Job Description into the dashboard.
2. **Text Extraction**: The FastAPI backend receives the upload in-memory and utilizes `PyPDF` to extract raw text from the PDF binary.
3. **Machine Learning Analysis (NLP)**:
   - **Embedding Generation**: The text from both the resume and the job description is passed through a pre-trained Sentence Transformer model (`all-MiniLM-L6-v2`) to generate dense vector embeddings.
   - **Semantic Comparison**: The system computes the Cosine Similarity between the two embeddings to derive a "Match Percentage".
   - **Skill Extraction**: A keyword/entity extraction heuristic identifies explicitly matched skills and highlights missing requirements.
4. **Insight Generation**: Based on the match percentage and missing skills, the system dynamically generates interview questions and improvement recommendations.
5. **Data Persistence**: The final structured analysis result is serialized into JSON and saved to the Database (`AnalysisHistory` table) with a direct Foreign Key link to the authenticated `User`.
6. **Delivery**: The JSON response is sent back to the React frontend, which renders it into beautiful, easy-to-read charts and cards.

---

## Tech Stack
- **Backend**: Python 3.10, FastAPI, SQLAlchemy, SQLite/PostgreSQL, Sentence Transformers, scikit-learn, PyPDF, PyJWT, Bcrypt
- **Frontend**: React.js, Vite, React Router, Tailwind CSS, Axios, Lucide Icons
- **Deployment**: Docker, Docker Compose, NGINX

## Architecture
The application follows a clean architecture pattern:
- `app/main.py`: Entry point and REST API routes.
- `app/db/`: Database configuration and sessions.
- `app/models/`: SQLAlchemy ORM models (Users, AnalysisHistory).
- `app/schemas/`: Pydantic validation schemas.
- `app/services/`: Core business logic (Authentication, PDF parsing, ML logic) separated from routing.

---

## Local Setup (Without Docker)

### 1. Backend Setup
```bash
# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the FastAPI server (Default uses SQLite for local dev)
uvicorn app.main:app --reload
```
The API will be available at http://localhost:8000 and docs at http://localhost:8000/docs.

### 2. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Start the dev server
npm run dev
```
The frontend will be available at http://localhost:5173.

---

## Production Setup (With Docker)

To run the entire stack (Database, FastAPI Backend, React Frontend via NGINX) using Docker:

```bash
# Build and start all services
docker-compose up --build -d
```

The application will be accessible at:
- **Frontend**: http://localhost
- **Backend API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs

---

## API Documentation
Once the backend is running, visit `/docs` to see the full interactive Swagger documentation.

**Public Endpoints:**
- `POST /signup`: Register a new user account.
- `POST /login`: Authenticate and receive a JWT access token.

**Protected Endpoints (Requires JWT):**
- `POST /analyze`: Upload a `resume` (PDF file) and a `job_description` (form string) to get an analysis result.
- `GET /analysis/history/`: Retrieve all past analysis runs belonging to the authenticated user.
- `GET /analysis/{id}`: Retrieve a specific analysis by its ID.
