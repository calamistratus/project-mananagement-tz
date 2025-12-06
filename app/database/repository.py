import json

from sqlalchemy import select
from sqlalchemy.orm.sync import update

from app.database.session_getter import get_session
from database.orm_schemas import Operators
from schemas import Operator


class OperatorsRepository:
    def __init__(self):
        self.session = get_session()

    def get_all(self, only_active: bool = True) -> list[Operator]:
        if only_active:
            query = select(Operators).where(Operators.is_active == True)
        else:
            query = select(Operators)
        with self.session() as session:
            result = session.execute(query).scalars().all()
        return [Operator.model_validate(operator_orm) for operator_orm in result]

    def create_operator(self, operator: Operator) -> bool:
        operator_orm = Operators(
            id=operator.id,
            limit=operator.limit,
            source_ids=str(json.dumps(operator.source_ids)),
            is_active=operator.is_active,
        )
        with self.session() as session:
            session.add(operator_orm)
            session.commit()
        return True

    def get_by_id(self, operator_id: int) -> Operator:
        query = select(Operators).where(Operators.id == operator_id)
        with self.session() as session:
            result = session.execute(query).scalar().first()
        return Operator.model_validate(result)

    def update_operator(self, operator: Operator) -> bool:
        operator_orm = Operators(
            id=operator.id,
            limit=operator.limit,
            source_ids=str(json.dumps(operator.source_ids)),
            is_active=operator.is_active,
        )
        query = select(Operators).where(Operators.id == operator.id)
        with self.session() as session:
            session.execute(query) = operator_orm
            session.commit()
        return True


