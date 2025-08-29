
import uvicorn
from github_integration.webhook_server import app

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
