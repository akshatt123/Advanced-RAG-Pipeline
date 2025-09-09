from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from .api import router as api_router
import os

app = FastAPI(
    title="Advanced Q&A System",
    description="Ask questions about your documents using AI",
    version="1.0.0"
)

# Include the API router
app.include_router(api_router, prefix="/api")

@app.get("/", response_class=HTMLResponse, tags=["Frontend"])
async def read_root():
    """User-friendly frontend interface."""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Advanced RAG System</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Inter', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }
            
            .container {
                max-width: 900px;
                margin: 0 auto;
                background: rgba(255, 255, 255, 0.95);
                backdrop-filter: blur(10px);
                padding: 40px;
                border-radius: 20px;
                box-shadow: 0 20px 40px rgba(0,0,0,0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
            
            .header {
                text-align: center;
                margin-bottom: 40px;
            }
            
            h1 {
                background: linear-gradient(135deg, #667eea, #764ba2);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
                font-size: 2.5rem;
                font-weight: 700;
                margin-bottom: 10px;
            }
            
            .subtitle {
                color: #6c757d;
                font-size: 1.1rem;
                font-weight: 400;
            }
            
            .form-container {
                background: white;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.05);
                margin-bottom: 30px;
            }
            
            .form-group {
                margin-bottom: 25px;
            }
            
            label {
                display: block;
                margin-bottom: 8px;
                font-weight: 600;
                color: #495057;
                font-size: 1rem;
            }
            
            textarea {
                width: 100%;
                padding: 16px;
                border: 2px solid #e9ecef;
                border-radius: 12px;
                font-size: 16px;
                font-family: inherit;
                resize: vertical;
                min-height: 120px;
                transition: all 0.3s ease;
                background: #f8f9fa;
            }
            
            textarea:focus {
                outline: none;
                border-color: #667eea;
                background: white;
                box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
            }
            
            textarea::placeholder {
                color: #adb5bd;
                font-style: italic;
            }
            
            button {
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                padding: 16px 32px;
                border: none;
                border-radius: 12px;
                cursor: pointer;
                font-size: 16px;
                font-weight: 600;
                width: 100%;
                transition: all 0.3s ease;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }
            
            button:hover:not(:disabled) {
                transform: translateY(-2px);
                box-shadow: 0 10px 25px rgba(102, 126, 234, 0.3);
            }
            
            button:disabled {
                background: #adb5bd;
                cursor: not-allowed;
                transform: none;
                box-shadow: none;
            }
            
            .response {
                margin-top: 25px;
                padding: 20px;
                border-radius: 12px;
                display: none;
                animation: fadeIn 0.5s ease;
            }
            
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(10px); }
                to { opacity: 1; transform: translateY(0); }
            }
            
            .loading {
                text-align: center;
                color: #6c757d;
                font-style: italic;
                background: #f8f9fa;
                border-left: 4px solid #667eea;
            }
            
            .error {
                background: linear-gradient(135deg, #ff6b6b, #ee5a52);
                color: white;
                border-left: 4px solid #dc3545;
            }
            
            .success {
                background: linear-gradient(135deg, #51cf66, #40c057);
                color: white;
                border-left: 4px solid #28a745;
            }
            
            .response-content {
                line-height: 1.6;
            }
            
            .response-content strong {
                display: block;
                margin-bottom: 10px;
                font-size: 1.1rem;
            }
            
            .footer {
                text-align: center;
                margin-top: 30px;
                color: #6c757d;
                font-size: 0.9rem;
            }
            
            .footer a {
                color: #667eea;
                text-decoration: none;
            }
            
            .footer a:hover {
                text-decoration: underline;
            }
            
            @media (max-width: 768px) {
                .container {
                    padding: 20px;
                    margin: 10px;
                }
                
                h1 {
                    font-size: 2rem;
                }
                
                .form-container {
                    padding: 20px;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🤖 Advanced RAG System</h1>
                <p class="subtitle">Ask questions about your documents and get AI-powered answers</p>
            </div>
            
            <div class="form-container">
                <form id="questionForm">
                    <div class="form-group">
                        <label for="question">Ask a question:</label>
                        <textarea 
                            id="question" 
                            name="question" 
                            placeholder="What would you like to know about your documents?"
                            required
                        ></textarea>
                    </div>
                    <button type="submit" id="submitBtn">Get Answer</button>
                </form>
                
                <div id="response" class="response">
                    <div id="responseContent" class="response-content"></div>
                </div>
            </div>
            
            <div class="footer">
                <p>Powered by <a href="https://langchain.com" target="_blank">LangChain</a> & <a href="https://chroma.ai" target="_blank">ChromaDB</a></p>
            </div>
        </div>

        <script>
            document.getElementById('questionForm').addEventListener('submit', async function(e) {
                e.preventDefault();
                
                const question = document.getElementById('question').value.trim();
                if (!question) return;
                
                const submitBtn = document.getElementById('submitBtn');
                const responseDiv = document.getElementById('response');
                const responseContent = document.getElementById('responseContent');
                
                // Show loading state
                submitBtn.disabled = true;
                submitBtn.textContent = 'Processing...';
                responseDiv.style.display = 'block';
                responseDiv.className = 'response loading';
                responseContent.innerHTML = 'Please wait while I process your question...';
                
                try {
                    const response = await fetch('/api/ask', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({ question: question })
                    });
                    
                    const data = await response.json();
                    
                    if (response.ok) {
                        responseDiv.className = 'response success';
                        responseContent.innerHTML = `<strong>Answer:</strong><br>${data.answer}`;
                    } else {
                        responseDiv.className = 'response error';
                        responseContent.innerHTML = `<strong>Error:</strong><br>${data.detail || 'Something went wrong'}`;
                    }
                } catch (error) {
                    responseDiv.className = 'response error';
                    responseContent.innerHTML = `<strong>Error:</strong><br>Failed to connect to the server. Make sure the server is running.`;
                } finally {
                    submitBtn.disabled = false;
                    submitBtn.textContent = 'Get Answer';
                }
            });
            
            // Auto-resize textarea
            const textarea = document.getElementById('question');
            textarea.addEventListener('input', function() {
                this.style.height = 'auto';
                this.style.height = this.scrollHeight + 'px';
            });
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)