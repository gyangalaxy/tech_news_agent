# HackerNews AI Analyst

A Streamlit-based AI agent that analyzes HackerNews stories to provide insights on tech trends, discussions, and developments. Uses LangGraph for agent orchestration and Groq's LLM for intelligent analysis.

## Objective

The goal of this project is to create an interactive AI-powered tool that helps users stay updated on the latest tech trends and discussions happening on HackerNews. By leveraging AI to analyze top stories and user comments, it provides engaging, journalistic-style insights into the tech world.

## Features

- **Real-time Story Fetching**: Retrieves the latest top stories from HackerNews API
- **AI-Powered Analysis**: Uses advanced language models to identify trends, controversies, and insights
- **Interactive Chat Interface**: Streamlit-based UI for natural conversation about tech topics
- **Trend Identification**: Automatically detects major tech trends and startup developments
- **Comment Analysis**: Processes user discussions to find valuable insights

## Architecture

The application is built using LangGraph, a framework for creating agent workflows. The architecture consists of a state graph with three main nodes:

1. **Fetch Stories Node**: Calls HackerNews API to get top stories
2. **Analyze Trends Node**: Uses LLM to analyze stories and identify patterns
3. **Generate Response Node**: Creates user-friendly responses based on analysis

```mermaid
graph TD
    A[User Input] --> B[Fetch Stories]
    B --> C[Analyze Trends]
    C --> D[Generate Response]
    D --> E[Streamlit UI]
```

### Key Components

- **app.py**: Main Streamlit application with chat interface
- **graph.py**: LangGraph state machine definition
- **agent.py**: LLM configuration and system instructions
- **tools.py**: HackerNews API integration tools
- **config.py**: Configuration settings

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd tech_news_agent
   ```

2. **Create virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the root directory:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Usage

1. **Run the application**:
   ```bash
   streamlit run app.py
   ```

2. **Interact with the agent**:
   - Open the Streamlit interface in your browser
   - Ask questions about tech trends, e.g., "What are the latest AI developments?" or "What's trending in startups?"
   - The agent will fetch current HackerNews stories and provide analysis

## Requirements

- Python 3.8 or higher
- Groq API key (sign up at [groq.com](https://groq.com))
- Internet connection for HackerNews API access

## Configuration

The application can be configured through:
- `config.py`: Model settings and API endpoints
- `.env`: Environment variables for API keys
- `agent.py`: LLM parameters and system instructions

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Technologies Used

- **Streamlit**: Web application framework
- **LangGraph**: Agent workflow orchestration
- **LangChain**: LLM integration
- **Groq**: Fast LLM inference
- **HackerNews API**: Data source for tech stories