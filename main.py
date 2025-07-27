from fastmcp import FastMCP
from dotenv import load_dotenv
from starlette.middleware import Middleware
from starlette.middleware.cors import CORSMiddleware

load_dotenv()

mcp = FastMCP(name="Notes App")

@mcp.tool()
def get_my_notes() -> str:
    """
    Get all notes for a user.
    """
    return "Here are your notes."

@mcp.tool()
def add_note(content: str) -> str:
    """
    Add a new note for the user.
    """
    return f"Note added: {content}"

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000,
        middleware=[
            Middleware(
                CORSMiddleware,
                allow_origins=["*"],
                allow_credentials=True,
                allow_methods=["*"],
                allow_headers=["*"],

            )
        ]
    )