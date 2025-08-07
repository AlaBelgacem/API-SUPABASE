from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client, Client
import os

app = FastAPI()

SUPABASE_URL = "https://34.65.2.190.nip.io/"
SUPABASE_KEY = "your-super-secret-and-long-postgres-password"
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)



# Enable CORS for Softr
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace with your Softr domain for security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Supabase file upload API is running"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()
    file_path = f"uploads/{file.filename}"
    
    res = supabase.storage.from_("user_uploads").upload(file_path, contents, {"content-type": file.content_type})
    
    if "error" in res:
        return {"error": res["error"]["message"]}
    
    file_url = supabase.storage.from_("user_uploads").get_public_url(file_path)
    return {"url": file_url}
