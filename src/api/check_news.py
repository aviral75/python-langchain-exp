from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict
# Import the new run method directly
from src.chains.option_news_llm_chain import run_options_analysis

# Initialize the FastAPI app
app = FastAPI(
    title="Options Trading News Analyzer",
    description="An API to analyze the impact of news on options trading for a stock.",
    version="1.0.0"
)

# 1. Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for development
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

# Define the input data model for the request body
class AnalysisRequest(BaseModel):
    stock_symbol: str
    news_article: str

# Define the API endpoint to perform the analysis
@app.post("/analyze_news", response_model=Dict[str, str])
async def analyze_news_impact(request: AnalysisRequest):
    """
    Analyzes a news article to predict its impact on options trading for a stock.
    """
    try:
        # Call the new run method with the request data
        response = run_options_analysis(
            stock_symbol=request.stock_symbol,
            news_article=request.news_article
        )
        return {"analysis_report": response.content}
    except Exception as e:
        return {"error": str(e)}