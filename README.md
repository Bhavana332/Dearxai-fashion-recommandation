DareX AI Fashion Recommendation System
Overview
This project is an AI-powered Fashion Outfit Recommendation System developed as part of the Dare XAI Machine Learning & AI Engineer Intern Assignment.

The system recommends complete outfit combinations based on user preferences such as gender, occasion, and fashion requirements. It generates curated outfit suggestions consisting of:

Topwear
Bottomwear
Footwear
Accessories
along with explainable reasoning for each recommendation.

Features
AI-Powered Outfit Recommendations
Generates complete outfit combinations tailored to the user's needs.

User-Aware Recommendations
Recommendations are filtered using:

Gender
Occasion
Fashion metadata
Explainable AI
Every outfit recommendation includes reasoning and compatibility scores to improve transparency.

Multiple Outfit Suggestions
Generates multiple curated outfit options instead of a single recommendation.

Interactive UI
Built using Streamlit with:

Product images
Brand information
Price details
Direct purchase links
Fashion Metadata Engine
Utilizes product metadata including:

Category
Gender
Occasion
Brand
Price
to create compatible outfit combinations.

System Architecture
User Input
    │
    ▼
Streamlit Interface
    │
    ▼
User Preference Processing
    │
    ▼
Metadata Filtering Engine
    │
    ▼
Outfit Compatibility Engine
    │
    ▼
Outfit Generator
    │
    ▼
Explainability Module
    │
    ▼
Recommended Outfits
Dataset
Dataset Source:

https://github.com/DarexAI-AI-Startup/ML-TASK

The dataset contains:

Product images
Product metadata
Categories
Brands
Gender information
Occasion information
Product URLs
Recommendation Pipeline
Step 1: User Input
Users provide:

Gender
Occasion
Style requirement
Example:

"I need a formal outfit for office meetings."

Step 2: Metadata Filtering
Products are filtered based on:

Gender
Occasion
Step 3: Outfit Generation
The system selects compatible:

Topwear
Bottomwear
Footwear
Accessories
while minimizing duplicate products across recommendations.

Step 4: Compatibility Scoring
Each outfit receives a compatibility score based on the completeness of the outfit combination.

Step 5: Explainability
The system generates a brief explanation describing why the outfit is suitable for the selected occasion.

Tech Stack
Frontend
Streamlit
Backend
Python
Data Processing
Pandas
NumPy
Recommendation Logic
Content-Based Filtering
Metadata-Based Compatibility Matching
Project Structure
ML-TASK-main/
│
├── app.py
├── recommender.py
├── products.csv
├── requirements.txt
├── README.md
└── assets/
Installation
Clone the repository:

git clone <repository-url>
cd ML-TASK-main
Install dependencies:

pip install -r requirements.txt
Run the application:

streamlit run app.py
Demo
The application allows users to:

Select gender
Select occasion
Describe fashion requirements
Generate AI-curated outfit recommendations
View product details and purchase links
Challenges Faced
Limited product diversity within certain categories
Outfit balancing across multiple recommendations
Handling missing product categories
Reducing duplicate outfit combinations
Future Improvements
Conversational AI Assistant
Integrate:

Gemini API
OpenAI GPT
Claude
to understand natural language fashion queries.

Fashion Embeddings
Use:

CLIP
FashionCLIP
SigLIP
for image-based similarity matching.

Vector Search
Implement:

FAISS
ChromaDB
Qdrant
for scalable outfit retrieval.

Personalized Recommendations
Incorporate:

Age
Style preferences
Historical interactions
User profiles
Multi-Modal Retrieval
Combine:

Images
Metadata
User queries
for more intelligent recommendations.

Author
Developed for the Dare XAI Machine Learning & AI Engineer Intern Assignment.

License
This project is intended for educational and evaluation purposes.