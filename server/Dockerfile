# Use Python 3.11 slim image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy server code
COPY server.py .

# Expose port (Render/SSE default)
EXPOSE 8000

# Run the server with SSE transport
# FastMCP automatically detects port from environment variable PORT if present
CMD ["python", "server.py", "--transport", "sse"]
