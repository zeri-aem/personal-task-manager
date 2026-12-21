from pydantic import BaseModel, Field, ConfigDict

# ConfigDict(extra="forbid") - rejects requests that have unexpected fields
# ex. frontend requests { title, id, description } to TaskCreate
# since there is id, the whole request will be rejected


# CREATE [incoming]
class TaskCreate(BaseModel):
  model_config = ConfigDict(extra="forbid")

  title: str = Field(min_length=1, max_length=100)
  description: str | None = None

# UPDATE [incoming]
class TaskUpdate(BaseModel):
  model_config = ConfigDict(extra="forbid")
  
  title: str | None = Field(
    default=None,
    min_length=1,
    max_length=100
  )
  description: str | None = None
  is_completed: bool | None = None


# RESPONSE [outgoing][response]
class TaskResponse(BaseModel): 
  # for the future: to make sure that object defined (class)
  # with fields can be accepted by TaskResponse [database]
  model_config = ConfigDict(from_attributes=True) 

  id: int 
  title: str 
  description: str | None 
  is_completed: bool 

# Method	Purpose
# model_dump()	Converts the entire schema into a dictionary 
# model_dump(exclude_unset=True)	Excludes fields not explicitly provided 
# model_dump(exclude_none=True)	Excludes fields whose values are None 
# model_dump(exclude={"id"})	Excludes a specific field 
# model_validate() Converts dictionary into a Pydantic object 
