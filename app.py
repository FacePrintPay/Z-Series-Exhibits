from fastapi import FastAPI
app=FastAPI(title='Z-Series-Exhibits')
@app.get('/api/health')
def h(): return {'status':'ok','node':'Z-Series-Exhibits'}
