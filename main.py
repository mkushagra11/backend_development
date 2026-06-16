
"""
Request /Rsposnse

Request Components
Type/Method
path
body
headers

Response COmponents
status code
body
headers
"""

from app.app import app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.app:app", host="0.0.0.0", port=8000, reload=True)
