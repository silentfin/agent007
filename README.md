# agent007
An AI coding agent that uses function calling to explore, read, and modify files in a working directory based on natural language instructions.

## Features
- Lists files and directories
- Reads file contents
- Writes or overwrites files
- Executes Python files with optional arguments

##  Getting Started
1. Clone the repository:
    ```bash
    git clone https://github.com/silentfin/agent007.git
    cd agent007
    ```

2. Install dependencies:  
    ```bash
    uv sync
    ```

3. Create a `.env` file in the root directory and add your Gemini API key:
    ```bash
    GEMINI_API_KEY=my_secret_api_key
    ```
  
4. Run the agent:
    ```bash
    uv run main.py "fix the bug plzzz, make no mistakes!"
    ```

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for more details.
