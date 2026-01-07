from fastapi import FastAPI

app=FastAPI(title='AgentOps')


@app.get('/health')
def health():
    return {
        "status":"ok"
    }