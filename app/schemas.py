from pydantic import BaseModel


class Operator(BaseModel):
    id: int
    is_active: bool
    limit: int
    source_ids: str  # json

    model_config = {
        'from_attributes' : True
    }


class Lead(BaseModel):
    pass

    model_config = {
        'from_attributes' : True
    }


class Source(BaseModel):
    id: int
    operator_ids: str  # json

    model_config = {
        'from_attributes' : True
    }


class Request(BaseModel):
    lead_id: str
    source_id: int
    text: str

    model_config = {
        'from_attributes' : True
    }
