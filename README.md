# Movie Management API

Submitted by:Sakshi Bhagat  
Email: bhagatsakshi39@gmail.com  

---
# Tech Stack
- Python 3.12
- FastAPI (API framework)
- SQLAlchemy (ORM, relational DB - using SQLite here)
- Pydantic (validation)
- Uvicorn (server)
- Pytest (for testing)



# How to Run the Project

1. download this repository

   https://github.com/sakshi123456sakshi/movie-api.git
   cd movie-api

2. Create virtual environment
   python -m venv .venv

3. Activate environment
    .venv\Scripts\activate

4. Install dependencies
    pip install -r requirements.txt

5. Run the server
    uvicorn app.main:app --reload

6. Open in browser
    http://127.0.0.1:8000/docs
