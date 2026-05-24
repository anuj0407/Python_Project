from datetime import datetime
from typing import Literal, Optional, Annotated
from pydantic import BaseModel, Field


class CreateTask(BaseModel):
    task_id : Annotated[str,Field(..., description='Task ID',examples=['T001','T002'])]
    task_name : Annotated[str,Field(..., description='Task Name')]
    description : Annotated[str , Field(description= 'Description of Task',default=None, max_length=180, min_length=10)]
    status : Annotated[Literal["True", "False"], Field(description='Status of Task' ,default= "False")]
    created_at : Annotated[Optional[datetime] , Field(default_factory=lambda: datetime.now(),description='Task creation timestamp (UTC)')]
    updated_at : Annotated[Optional[datetime] ,Field(default= None, description='Task updation timestamp (UTC)')]

class UpdateTask(BaseModel):
    task_name : Annotated[Optional[str],Field(default=None, description='Task Name')]
    description : Annotated[Optional[str] , Field(default=None,description= 'Description of Task', max_length=180, min_length=10)]
    status : Annotated[Optional[Literal["True", "False"]], Field(description='Status of Task' ,default= "False")]
    updated_at : Annotated[Optional[datetime] , Field(default= lambda: datetime.now(), description='Task updation timestamp (UTC)')]

