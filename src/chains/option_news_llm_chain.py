from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from src.prompts.options_trading_prompt import options_trading_prompt
from langchain_core.output_parsers import PydanticOutputParser
from src.clients.llm_client import get_llm
from src.models.StockAnalysis import StockAnalysis

def get_options_analysis_chain():
    """
    Creates and returns a LangChain expression language (LCEL) chain
    for analyzing news' impact on options trading.
    """
    llm = get_llm()
    parser = PydanticOutputParser(pydantic_object=StockAnalysis)

    format_instructions = parser.get_format_instructions()
    
    # The chain is a simple sequence: prompt -> llm
    analysis_chain = options_trading_prompt.partial(format_instructions=format_instructions) | llm 
    return analysis_chain

def run_options_analysis(stock_symbol: str, news_article: str) :
    """
    Runs the LangChain to analyze news and its impact on a stock.
    
    Args:
        stock_symbol (str): The symbol of the stock (e.g., "AAPL").
        news_article (str): The text of the news article.
    
    Returns:
        The response from the LLM.
    """
    analysis_chain = get_options_analysis_chain()
    response = analysis_chain.invoke(
        {
            "stock_symbol": stock_symbol,
            "news_article": news_article
        }
    )
    return response
