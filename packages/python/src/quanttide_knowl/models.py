"""量潮知识工程数据模型。

三层结构：Domain（领域）→ Ontology（本体）→ Instance（实例）。
每层通过 UUID 唯一标识，并引用父层 ID 建立关联。

使用流程：
    >>> import uuid
    >>> from quanttide_knowl.models import Domain, Ontology, Instance

    # 1. 创建领域
    >>> d = Domain(name="garment-data", label="制衣数据",
    ...     description="中小制衣厂数据管理")

    # 2. 在领域下创建本体
    >>> o = Ontology(name="data-pipeline", label="数据管道",
    ...     description="数据采集清洗加工链路", domain=d.id)

    # 3. 在本体下创建实例
    >>> inst = Instance(name="factory-pipeline", label="工厂清洗管道",
    ...     description="清洗 Excel 和业务系统数据", ontology=o.id)

    >>> isinstance(d.id, uuid.UUID) and isinstance(o.id, uuid.UUID) and isinstance(inst.id, uuid.UUID)
    True
    >>> inst.ontology == o.id
    True
    >>> o.domain == d.id
    True
"""

import uuid

from pydantic import BaseModel, Field
from quanttide import DescriptionField, IdField, LabelField, NameField


class Domain(BaseModel):
    """知识领域。

    一个领域代表一个知识领域的建模结果，包含本体、实例。

    Usage:
        >>> d = Domain(name="garment-data", label="制衣数据",
        ...     description="中小制衣厂数据管理，涵盖裁剪、缝制、后整等环节的数据采集与清洗")
        >>> d.name
        'garment-data'
        >>> d.label
        '制衣数据'
    """

    id: IdField = Field(default_factory=uuid.uuid4)
    name: NameField = ""
    label: LabelField = ""
    description: DescriptionField = ""


class Ontology(BaseModel):
    """本体定义。

    Usage:
        >>> d = Domain(name="garment-data", label="制衣数据")
        >>> o = Ontology(name="data-pipeline", label="数据管道",
        ...     description="数据从源头到目标的处理链路，如采集->清洗->精炼->建模->可视化。",
        ...     domain=d.id)
        >>> isinstance(o.id, uuid.UUID)
        True
        >>> o.name
        'data-pipeline'
        >>> o.domain == d.id
        True
    """

    id: IdField = Field(default_factory=uuid.uuid4)
    name: NameField = ""
    label: LabelField = ""
    description: DescriptionField = ""
    domain: uuid.UUID | None = None


class Instance(BaseModel):
    """本体实例。

    超出核心字段的杂项字段会折叠到 data dict 中。

    Usage:
        >>> onto = Ontology(name="data-pipeline", label="数据管道",
        ...     description="数据从源头到目标的处理链路")
        >>> inst = Instance(name="factory-cleaning-pipeline", label="工厂数据清洗管道",
        ...     description="清洗散落在 Excel 和各种业务系统的制衣数据，使用 Python 处理后入仓",
        ...     ontology=onto.id)
        >>> inst.label
        '工厂数据清洗管道'
        >>> inst.ontology == onto.id
        True
    """

    id: IdField = Field(default_factory=uuid.uuid4)
    name: NameField = ""
    label: LabelField = ""
    description: DescriptionField = ""
    ontology: uuid.UUID | None = None
