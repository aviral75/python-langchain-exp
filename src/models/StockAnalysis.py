from pydantic import BaseModel, Field
from typing import Optional

class StockAnalysis(BaseModel):
    """Structured analysis of a news article's impact on a stock."""
    # 🌟 FIX 1: Add alias for CamelCase from LLM output
    stock_symbol: str = Field(..., description="The stock symbol being analyzed.", alias="stockSymbol") 
    
    # Ensure all required fields are present and use the correct alias if the LLM changes names
    sentiment: str = Field(..., description="The overall sentiment of the news article...", alias="sentiment") # Assuming LLM will use 'sentiment'
    key_factors: list[str] = Field(None, description="A list of key factors from the news article...", alias="keyFactors") # Adjust alias if needed
    potential_impact: Optional[str] = Field(None, description="A detailed explanation of the potential impact...", alias="potentialImpact") # Adjust alias if needed
    recommendations: Optional[str] = Field(None, description="Recommendation (Buy/Sell/Hold)", alias="recommendations") # Adjust alias if needed
    
    # You must ensure the LLM generates the JSON exactly with these keys (aliases).
    
    # NOTE: You must also ensure the old fields like 'newsArticle' and 'impactAnalysis' 
    # are removed from the JSON output by updating your prompt instructions!