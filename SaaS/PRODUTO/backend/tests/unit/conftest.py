"""
Fixtures reutilizáveis que constroem objetos de domínio válidos.
Cada teste parte de um objeto válido e muta apenas o que quer testar.
"""
import pytest

from domain.entities.produto import (
    BarCode, Classification, Color, Detail,
    Product, Reference, ReferenceCategory, Supplier, WebData,
)


def make_classification(type_code: int, code: str = "1", name: str = "VALOR") -> Classification:
    return Classification(typeCode=type_code, typeName=f"CLASS_{type_code}", code=code, name=name)


def make_all_required_classifications() -> list[Classification]:
    """Retorna as 12 classificações obrigatórias + as de integração comuns."""
    type_codes = {
        100: ("095", "SAP CASUAL"),
        101: ("374", "CELTA/SUEDE"),
        102: ("1", "MASCULINO"),
        103: ("1000", "COLECAO QUADRANT"),
        104: ("1", "BORRACHA"),
        105: ("1", "CNS"),
        106: ("17", "CASUAL AMARRAR BORRACHA"),
        107: ("2", "CALCADOS"),
        108: ("1", "SAP. LINHA"),
        109: ("19898", "PADUA-20"),
        110: ("1695", "TJ IND. E COM."),
        112: ("01", "PARES"),
    }
    return [
        Classification(typeCode=tc, typeName=f"CLASS_{tc}", code=code, name=name)
        for tc, (code, name) in type_codes.items()
    ]


def make_valid_product(
    code: int = 18128,
    sku: str = "8880000181280",
    size: str = "37",
    is_ecommerce: bool = False,
) -> Product:
    classifications = make_all_required_classifications()
    if is_ecommerce:
        classifications.append(make_classification(113, "1", "SIM"))

    return Product(
        code=code,
        sku=sku,
        name=f"PRODUTO TESTE {size}",
        ncm="64039990",
        ipi=0.0,
        cst="0",
        cest=None,
        measuredUnit="PC",
        size=size,
        weight=1.0,
        isActive=True,
        isBlocked=False,
        barCodes=[
            BarCode(code="1234567890123", quantity=1, isMainCode=True),
            BarCode(code="198980001001", quantity=1, isMainCode=False),
        ],
        classifications=classifications,
        suppliers=[Supplier(code=1, cpfCnpj="00000000000100", name="FORNECEDOR", isDefault=True)],
        webData=[
            WebData(description="Descrição do produto", height=12.0, width=20.0, length=34.0)
        ] if is_ecommerce else [],
        manufacturers=[],
        conservationInstructions=[],
    )


def make_valid_color(products: list[Product] | None = None) -> Color:
    return Color(
        code="0001",
        name="PRETO",
        products=products or [make_valid_product()],
    )


def make_valid_reference(colors: list[Color] | None = None) -> Reference:
    return Reference(
        ReferenceCode="095 374 19898",
        referenceId=1896,
        name="SAP CASUAL CELTA/SUEDE PADUA 20",
        description="SAPATO CASUAL MASCULINO OXFORD PADUA 20",
        descriptive="ALERTA: Forma Padrão.",
        gridCode=2,
        grid=["37", "38", "39", "40"],
        weight=1.0,
        height=12.0,
        width=20.0,
        length=34.0,
        packWeight=1.0,
        packHeight=12.0,
        packWidth=20.0,
        packLength=34.0,
        details=[
            Detail(typeCode=1, type="Description", auxiliaryType="Descrição", description="<p>Desc</p>"),
            Detail(typeCode=4, type="4", auxiliaryType="Tags", description="casual, oxford"),
        ],
        composition=[],
        referenceCategories=[
            ReferenceCategory(code=12, name="CASUAL", type=1),
            ReferenceCategory(code=17, name="OXFORD", type=2),
        ],
        colors=colors or [make_valid_color()],
    )
