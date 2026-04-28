from typing import Any, Optional
from pydantic import BaseModel


class BarCode(BaseModel):
    code: str
    quantity: int
    isMainCode: bool


class Classification(BaseModel):
    typeCode: int
    typeName: str
    typeNameAux: Optional[str] = None
    code: str
    name: str
    nameAux: Optional[str] = None


class Supplier(BaseModel):
    code: int
    cpfCnpj: str
    name: str
    originalCode: Optional[str] = None
    isDefault: bool


class WebData(BaseModel):
    description: Optional[str] = None
    descriptive: Optional[str] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    width: Optional[float] = None
    length: Optional[float] = None
    packWeight: Optional[float] = None
    packHeight: Optional[float] = None
    packWidth: Optional[float] = None
    packLength: Optional[float] = None
    status: Optional[int] = None


class ReferenceCodeSequence(BaseModel):
    code: str
    name: str
    referenceId: int
    parentCode: int


class Product(BaseModel):
    code: int
    sku: str
    name: str
    ncm: Optional[str] = None
    ipi: Optional[float] = None
    cst: Optional[str] = None
    cest: Optional[str] = None
    prefixEanGtin: Optional[str] = None
    measuredUnit: Optional[str] = None
    size: str
    weight: Optional[float] = None
    isActive: bool
    isBlocked: bool
    isFinishedProduct: bool = False
    isRawMaterial: bool = False
    minimumStockAmount: Optional[float] = None
    maximumStockAmount: Optional[float] = None
    idealStockAmount: Optional[float] = None
    SalesStartDate: Optional[str] = None
    SalesEndDate: Optional[str] = None
    barCodes: list[BarCode] = []
    classifications: list[Classification] = []
    additionalFields: list[Any] = []
    suppliers: list[Supplier] = []
    manufacturers: list[Any] = []
    referenceCodeSequences: list[ReferenceCodeSequence] = []
    webData: list[WebData] = []
    webDetail: list[Any] = []
    branchesProductBlocked: list[Any] = []
    conservationInstructions: list[Any] = []


class Color(BaseModel):
    code: str
    name: str
    groupName: Optional[str] = None
    auxiliaryCode: Optional[str] = None
    auxiliaryName: Optional[str] = None
    pantoneCode: Optional[str] = None
    products: list[Product] = []


class Detail(BaseModel):
    typeCode: int
    type: str
    auxiliaryType: str
    title: Optional[str] = None
    description: Optional[str] = None


class ReferenceCategory(BaseModel):
    code: int
    name: str
    type: int


class Reference(BaseModel):
    ReferenceCode: str
    referenceId: int
    lastReferenceCode: Optional[str] = None
    name: str
    description: Optional[str] = None
    descriptive: Optional[str] = None
    gridCode: Optional[int] = None
    grid: list[str] = []
    weight: Optional[float] = None
    height: Optional[float] = None
    width: Optional[float] = None
    length: Optional[float] = None
    packWeight: Optional[float] = None
    packHeight: Optional[float] = None
    packWidth: Optional[float] = None
    packLength: Optional[float] = None
    observations: Optional[str] = None
    details: list[Detail] = []
    composition: list[Any] = []
    referenceCategories: list[ReferenceCategory] = []
    colors: list[Color] = []


class TotvsProductPage(BaseModel):
    count: int
    totalPages: int
    hasNext: bool
    totalItems: int
    items: list[Reference]
