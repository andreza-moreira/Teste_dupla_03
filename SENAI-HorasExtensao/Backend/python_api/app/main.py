from fastapi import FastAPI
# from routes import auth, admin, students, professors

# ADIÇÃO DO ROUTER DE PROJETOS
from app.routes import auth, admin, students, professors, projects

app = FastAPI()

app.include_router(auth.router)
app.include_router(admin.router)
app.include_router(students.router)
app.include_router(professors.router)

# ADIÇÃO DO ROUTER DE PROJETOS
app.include_router(projects.router)