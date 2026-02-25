import sqlite3
from typing import List, Optional
from fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("NotesManager")

# Database setup
DB_PATH = "notes.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

# Initialize DB on startup
init_db()

@mcp.tool()
def add_note(title: str, content: str) -> str:
    """Add a new note to the database.
    
    Args:
        title: The title of the note.
        content: The body content of the note.
    """
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO notes (title, content) VALUES (?, ?)", (title, content))
        conn.commit()
    return f"Successfully added note: {title}"

@mcp.tool()
def list_notes() -> str:
    """List all notes in the database."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, created_at FROM notes ORDER BY created_at DESC")
        notes = cursor.fetchall()
    
    if not notes:
        return "No notes found."
    
    output = "Notes List:\n"
    for note in notes:
        output += f"- [{note[0]}] {note[1]} (Created: {note[2]})\n"
    return output

@mcp.tool()
def search_notes(query: str) -> str:
    """Search for notes by title or content.
    
    Args:
        query: The search term.
    """
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, title, content FROM notes WHERE title LIKE ? OR content LIKE ?", 
            (f"%{query}%", f"%{query}%")
        )
        results = cursor.fetchall()
    
    if not results:
        return f"No notes found matching '{query}'."
    
    output = f"Search Results for '{query}':\n"
    for res in results:
        output += f"--- ID: {res[0]} ---\nTitle: {res[1]}\nContent: {res[2]}\n\n"
    return output

if __name__ == "__main__":
    # FastMCP automatically handles stdio and sse when run
    mcp.run()
