# Agentic AI Data Agent

A multi-agent data engineering system that turns natural-language requests into SQL analytics and automated ETL workflows using LangGraph, LangChain, PostgreSQL and Pandas.

## Overview

The system uses a router agent to classify incoming requests and delegate them to one of two specialized agents: a SQL Analyst or a ReAct-based ETL Analyst.

```mermaid
flowchart TD
    U[User request] --> R[Router Agent]
    R -->|SQL| S[SQL Analyst]
    R -->|ETL| E[ETL Analyst]
    S --> P[(PostgreSQL)]
    E --> A[REST APIs and files]
    P --> F[Final response]
    A --> F
```

## Architecture

### 1. Router Agent

- Uses structured LLM output to classify requests as SQL or ETL tasks.
- Delegates requests to the appropriate LangGraph workflow.

![Router architecture](data_agent_graph.png)

### 2. SQL Analyst

A seven-node workflow designed to generate, validate and execute PostgreSQL queries:

1. Refine the user's question.
2. Retrieve database schema and sample records.
3. Generate context-aware SQL.
4. Evaluate query safety using structured LLM output.
5. Execute approved queries.
6. Reject queries that fail validation (alternative branch).
7. Generate a human-readable response from query results.

The workflow uses tiered LLM selection to balance reasoning requirements and cost.

![SQL Analyst architecture](sql_agent_graph.png)

### 3. ETL Analyst

A ReAct-based agent that selects and invokes specialized tools based on the user's request.

| Tool | Purpose |
| --- | --- |
| `extract_load_tool` | Extract REST API data, normalize JSON and save it locally. |
| `transform_load_tool` | Inspect sample records, generate Pandas transformation code and execute it. |

Supported file formats: CSV, JSON Lines and Parquet.

![ETL Analyst architecture](etl_analyst_graph.png)

## Technology Stack

- **Agent orchestration:** LangGraph, LangChain
- **LLM:** OpenAI
- **Database:** PostgreSQL, psycopg2
- **Data processing:** Python, Pandas
- **API ingestion:** Requests
- **Structured validation:** Pydantic
- **Dependency management:** uv

## Project Structure

```text
ai_data_agent/
├── agents/
│   ├── data_agent.py
│   ├── sql_analyst.py
│   └── etl_analyst.py
├── models/
│   └── schema.py
├── utils/
│   ├── database.py
│   ├── etl_tools.py
│   └── llm_pick.py
├── data/
│   ├── extract/
│   └── transform/
├── feed_db.py
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting Started

### Prerequisites

- Python (version specified in `.python-version`)
- uv
- PostgreSQL
- API credentials for the configured LLM provider

### Installation

```bash
git clone https://github.com/khanmustaaq/ai_data_agent.git
cd ai_data_agent
uv sync
```

Create a local `.env` file with the database connection settings and LLM credentials. Example configuration (confirm variable names against `utils/llm_pick.py` and the database configuration):

```dotenv
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
host=localhost
port=5432
user=your_postgres_user
password=your_postgres_password
database=your_database_name
```

Never commit `.env` or API credentials. Prepare the PostgreSQL database and required tables using the sample data and `feed_db.py` as appropriate for your local setup.

### Run

```bash
uv run python agents/data_agent.py
```

Modify the example input in the entry point to experiment with different requests.

## Example Use Cases

### Natural-language SQL analytics

**Request:** What types of payment methods are available in our database?

The SQL Analyst retrieves schema context, generates a query, validates it and returns a readable answer. A successful standalone test returned Apple Pay, credit card, debit card, Google Pay and PayPal.

### REST API ingestion

**Request:** Extract data from `https://pokeapi.co/api/v2/pokemon` and save it as CSV in `data/extract`.

The router delegates the request to the ETL Analyst, which invokes the extraction tool and writes `data/extract/extracted_data.csv`. This routing and extraction path has been demonstrated successfully.

### Dynamic data transformation

**Example request:** Read the extracted CSV, select the required columns and save the transformed dataset as Parquet in `data/transform`.

The ETL Analyst is designed to inspect sample data and generate Pandas transformation code dynamically. This example illustrates the intended workflow, not a verified test result.

## Limitations and Future Improvements

This is a portfolio prototype, not a production-ready service.

- LLM-based SQL validation is not a security boundary. Use a least-privilege, read-only database role and enforce query restrictions independently.
- Dynamic Python execution currently requires trusted inputs and an isolated environment; do not expose unrestricted execution to untrusted users.
- API extraction currently expects a JSON response containing a `results` field.
- Expand end-to-end tests for SQL routing, transformations and all supported output formats.
- Add structured logging, retries, execution limits and automated evaluation datasets.
- Introduce sandboxed transformation execution and a user-facing interface.

## Author

**Mustaaq Ahmed Khan**

- GitHub: [khanmustaaq](https://github.com/khanmustaaq)
