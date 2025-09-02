# Personnel Agent

This project implements an AI agent that can answer questions about personnel data from a database.

## Setup

### 1. Install Dependencies

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

### 2. Set up PostgreSQL

1.  Make sure you have PostgreSQL installed and running on your local machine.
2.  Create a database named `personnel_db`.
3.  Create a user `user` with password `password` and grant it access to the `personnel_db` database.
4.  Run the `init.sql` script to create the `personnel` table and populate it with sample data:

    ```bash
    psql -U user -d personnel_db -a -f data/init.sql
    ```

    You may need to adjust the `psql` command based on your PostgreSQL setup.

### 3. Set up Ollama

1.  Download and install Ollama from the [official website](https://ollama.com/).
2.  Pull the `phi3` model:

    ```bash
    ollama pull qwen
    ```

### 4. Run the Application

To run the FastAPI application, use the following command:

```bash
uvicorn api.main:app --reload
```

The application will be available at `http://127.0.0.1:8000`.

## Usage

To use the personnel agent, send a POST request to the `/agent` endpoint with a JSON body containing your query.

Here is an example using `curl`:

```bash
curl -X POST "http://127.0.0.1:8000/agent" \
-H "Content-Type: application/json" \
-d '{"query": "What is the email address for Jane Smith?"}'
```
