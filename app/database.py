from sqlmodel import SQLModel, create_engine, Session

# 1. The File Name
# This will create a physical file named "educore.db" in your project folder.
sqlite_file_name = "educore.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

# 2. The Engine
# The engine is the car that drives our data to the database.
# connect_args={"check_same_thread": False} is needed specifically for SQLite.
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

# 3. The Table Creator
# This function looks at all our code and creates the tables (columns) automatically.
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

# 4. The Session Dependency
# This allows each request to get its own fresh connection to the DB.
def get_session():
    with Session(engine) as session:
        yield session