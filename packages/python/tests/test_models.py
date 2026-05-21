import uuid

import pytest
from pydantic import BaseModel, ValidationError
from quanttide import NameField

from quanttide_knowl.models import Domain, Instance, Ontology


class TestNameField:
    def test_valid(self):
        class M(BaseModel):
            name: NameField

        m = M(name="valid-slug-name")
        assert m.name == "valid-slug-name"

    def test_default_to_empty_string(self):
        class M(BaseModel):
            name: NameField = ""

        m = M()
        assert m.name == ""

    def test_rejects_too_long(self):
        class M(BaseModel):
            name: NameField = ""

        with pytest.raises(ValidationError):
            M(name="x" * 101)


class TestDomain:
    def test_defaults(self):
        d = Domain()
        assert isinstance(d.id, uuid.UUID)
        assert d.name == ""
        assert d.label == ""
        assert d.description == ""

    def test_with_values(self):
        d = Domain(name="garment-data", label="制衣数据", description="中小制衣厂数据管理")
        assert d.name == "garment-data"
        assert d.label == "制衣数据"
        assert d.description == "中小制衣厂数据管理"

    def test_model_dump(self):
        d = Domain(name="garment-data", label="制衣数据")
        data = d.model_dump()
        assert isinstance(data["id"], uuid.UUID)
        assert data["name"] == "garment-data"
        assert data["label"] == "制衣数据"


class TestOntology:
    def test_defaults(self):
        o = Ontology()
        assert isinstance(o.id, uuid.UUID)
        assert o.name == ""
        assert o.label == ""
        assert o.domain is None

    def test_with_values(self):
        domain_id = uuid.uuid4()
        o = Ontology(name="data-pipeline", label="数据管道", description="数据从源头到目标的处理链路", domain=domain_id)
        assert o.name == "data-pipeline"
        assert o.label == "数据管道"
        assert o.domain == domain_id

    def test_label_too_long(self):
        with pytest.raises(ValidationError):
            Ontology(label="x" * 51)


class TestInstance:
    def test_defaults(self):
        inst = Instance()
        assert isinstance(inst.id, uuid.UUID)
        assert inst.name == ""
        assert inst.label == ""
        assert inst.description == ""
        assert inst.ontology is None

    def test_with_uuid_reference(self):
        onto_id = uuid.uuid4()
        inst = Instance(name="factory-cleaning-pipeline", label="工厂数据清洗管道", ontology=onto_id,
                        description="清洗散落在 Excel 和各种业务系统的制衣数据，使用 Python 处理后入仓")
        assert inst.name == "factory-cleaning-pipeline"
        assert inst.label == "工厂数据清洗管道"
        assert inst.ontology == onto_id
        assert "Excel" in inst.description
