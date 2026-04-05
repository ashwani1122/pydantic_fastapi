from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime

# -------------------------------------------------------------------
# Tags
# -------------------------------------------------------------------
class TagBase(BaseModel):
    name: str

class TagCreate(TagBase):
    pass

class Tag(TagBase):
    id: int
    
    # This tells Pydantic it's reading from a SQLAlchemy database model
    model_config = ConfigDict(from_attributes=True)

# -------------------------------------------------------------------
# Tasks
# -------------------------------------------------------------------
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    is_completed: bool = False

class TaskCreate(TaskBase):
    project_id: Optional[int] = None

class Task(TaskBase):
    id: int
    created_at: datetime
    owner_id: int
    project_id: Optional[int]
    tags: List[Tag] = [] # A task can have many tags
    
    model_config = ConfigDict(from_attributes=True)

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None
# -------------------------------------------------------------------
# Projects
# -------------------------------------------------------------------
class ProjectBase(BaseModel):
    title: str
    description: Optional[str] = None

class ProjectCreate(ProjectBase):
    pass

class Project(ProjectBase):
    id: int
    owner_id: int
    tasks: List[Task] = [] # A project can have many tasks
    
    model_config = ConfigDict(from_attributes=True)

# -------------------------------------------------------------------
# Users
# -------------------------------------------------------------------
class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str # Notice password is ONLY in the Create schema!

class User(UserBase):
    id: int
    # We leave out the password here so it never gets sent back to the user
    
    model_config = ConfigDict(from_attributes=True)