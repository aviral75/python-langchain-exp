from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from src.models.StockAnalysis import StockAnalysis


options_trading_prompt  = ChatPromptTemplate.from_template(
        """
        Analyze the following news article for its impact on a stock and format the response as JSON.
        
        Stock Symbol: {stock_symbol}
        News Article: {news_article}

        {format_instructions}
        """
    )
