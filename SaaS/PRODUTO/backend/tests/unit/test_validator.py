"""
Testes unitários do domain/services/validator.py.

Cada teste parte de um objeto VÁLIDO (via conftest) e muta apenas
o campo que quer exercitar — deixando o motivo do erro inequívoco.
"""
import pytest

from domain.entities.produto import BarCode, Classification, Color, Supplier, WebData
from domain.entities.validation import Severity
from domain.services.validator import validate_references

from tests.unit.conftest import (
    make_valid_color,
    make_valid_product,
    make_valid_reference,
    make_classification,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def rules_found(references, *expected_rules: str) -> set[str]:
    items = validate_references(references)
    return {i.rule for i in items} & set(expected_rules)


def assert_rule(references, rule: str, severity: Severity | None = None) -> None:
    items = validate_references(references)
    matched = [i for i in items if i.rule == rule]
    assert matched, f"Regra '{rule}' não foi disparada"
    if severity:
        assert matched[0].severity == severity, (
            f"Severidade esperada {severity}, encontrada {matched[0].severity}"
        )


def assert_no_rule(references, rule: str) -> None:
    items = validate_references(references)
    found = [i for i in items if i.rule == rule]
    assert not found, f"Regra '{rule}' não deveria ter sido disparada"


# ---------------------------------------------------------------------------
# Happy path
# ---------------------------------------------------------------------------

class TestHappyPath:
    def test_referencia_valida_sem_erros_criticos(self):
        ref = make_valid_reference()
        items = validate_references([ref])
        criticos = [i for i in items if i.severity == Severity.CRITICAL]
        assert criticos == [], f"Esperava zero críticos, encontrei: {[i.rule for i in criticos]}"

    def test_produto_ecommerce_valido_sem_erros_criticos(self):
        product = make_valid_product(is_ecommerce=True)
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        items = validate_references([ref])
        criticos = [i for i in items if i.severity == Severity.CRITICAL]
        assert criticos == []


# ---------------------------------------------------------------------------
# Nível Referência — Críticos
# ---------------------------------------------------------------------------

class TestReferenceCriticos:
    def test_grid_vazia(self):
        ref = make_valid_reference()
        ref.grid = []
        assert_rule([ref], "GRID_EMPTY", Severity.CRITICAL)

    def test_sem_cores(self):
        ref = make_valid_reference()
        ref.colors = []
        assert_rule([ref], "COLORS_EMPTY", Severity.CRITICAL)


# ---------------------------------------------------------------------------
# Nível Referência — Alertas
# ---------------------------------------------------------------------------

class TestReferenceAlertas:
    @pytest.mark.parametrize("field", ["packWeight", "packHeight", "packWidth", "packLength"])
    def test_dimensao_embalagem_nula(self, field):
        ref = make_valid_reference()
        setattr(ref, field, None)
        assert_rule([ref], f"{field.upper()}_NULL", Severity.WARNING)

    @pytest.mark.parametrize("field", ["weight", "height", "width", "length"])
    def test_dimensao_produto_nula(self, field):
        ref = make_valid_reference()
        setattr(ref, field, None)
        assert_rule([ref], f"{field.upper()}_NULL", Severity.WARNING)

    @pytest.mark.parametrize("field", ["weight", "height", "width", "length"])
    def test_dimensao_produto_zero(self, field):
        ref = make_valid_reference()
        setattr(ref, field, 0)
        assert_rule([ref], f"{field.upper()}_NULL", Severity.WARNING)

    def test_sem_detail_descricao(self):
        ref = make_valid_reference()
        ref.details = [d for d in ref.details if d.typeCode != 1]
        assert_rule([ref], "DETAILS_NO_DESCRIPTION", Severity.WARNING)

    def test_sem_detail_tags(self):
        ref = make_valid_reference()
        ref.details = [d for d in ref.details if d.typeCode != 4]
        assert_rule([ref], "DETAILS_NO_TAGS", Severity.WARNING)

    def test_sem_categoria_principal(self):
        ref = make_valid_reference()
        ref.referenceCategories = [c for c in ref.referenceCategories if c.type != 1]
        assert_rule([ref], "NO_MAIN_CATEGORY", Severity.WARNING)


# ---------------------------------------------------------------------------
# Nível Referência — Informativos
# ---------------------------------------------------------------------------

class TestReferenceInformativos:
    def test_descriptive_nulo(self):
        ref = make_valid_reference()
        ref.descriptive = None
        assert_rule([ref], "DESCRIPTIVE_NULL", Severity.INFO)

    def test_descriptive_preenchido_nao_dispara(self):
        ref = make_valid_reference()
        ref.descriptive = "Texto de aviso"
        assert_no_rule([ref], "DESCRIPTIVE_NULL")

    def test_composition_vazia(self):
        ref = make_valid_reference()
        ref.composition = []
        assert_rule([ref], "COMPOSITION_EMPTY", Severity.INFO)


# ---------------------------------------------------------------------------
# Nível Produto — Críticos
# ---------------------------------------------------------------------------

class TestProductCriticos:
    def test_ncm_nulo(self):
        product = make_valid_product()
        product.ncm = None
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "NCM_NULL", Severity.CRITICAL)

    def test_ncm_invalido_menos_de_8_digitos(self):
        product = make_valid_product()
        product.ncm = "6403"
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "NCM_INVALID", Severity.CRITICAL)

    def test_ncm_valido_8_digitos_nao_dispara(self):
        product = make_valid_product()
        product.ncm = "64039990"
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_no_rule([ref], "NCM_INVALID")
        assert_no_rule([ref], "NCM_NULL")

    def test_cst_nulo(self):
        product = make_valid_product()
        product.cst = None
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "CST_NULL", Severity.CRITICAL)

    def test_cst_string_vazia_nao_e_nulo(self):
        product = make_valid_product()
        product.cst = "0"
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_no_rule([ref], "CST_NULL")

    def test_cest_nulo_com_produto_st(self):
        product = make_valid_product()
        product.cest = None
        product.classifications.append(make_classification(111, "1", "SIM"))
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "CEST_NULL_WITH_ST", Severity.CRITICAL)

    def test_cest_nulo_sem_st_nao_dispara(self):
        product = make_valid_product()
        product.cest = None
        product.classifications = [c for c in product.classifications if c.typeCode != 111]
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_no_rule([ref], "CEST_NULL_WITH_ST")

    def test_unidade_medida_nula(self):
        product = make_valid_product()
        product.measuredUnit = None
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "MEASURED_UNIT_NULL", Severity.CRITICAL)

    def test_sem_codigo_barras_principal(self):
        product = make_valid_product()
        product.barCodes = [BarCode(code="198980001001", quantity=1, isMainCode=False)]
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "NO_MAIN_BARCODE", Severity.CRITICAL)

    def test_codigo_barras_principal_nao_ean13(self):
        product = make_valid_product()
        product.barCodes = [BarCode(code="123456", quantity=1, isMainCode=True)]
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "BARCODE_INVALID_EAN13", Severity.CRITICAL)

    def test_codigo_barras_ean13_valido_nao_dispara(self):
        product = make_valid_product()
        product.barCodes = [BarCode(code="1234567890123", quantity=1, isMainCode=True)]
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_no_rule([ref], "BARCODE_INVALID_EAN13")
        assert_no_rule([ref], "NO_MAIN_BARCODE")

    def test_sem_fornecedor_padrao(self):
        product = make_valid_product()
        product.suppliers = [
            Supplier(code=1, cpfCnpj="00000000000100", name="FORNECEDOR", isDefault=False)
        ]
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "NO_DEFAULT_SUPPLIER", Severity.CRITICAL)

    def test_lista_fornecedores_vazia(self):
        product = make_valid_product()
        product.suppliers = []
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "NO_DEFAULT_SUPPLIER", Severity.CRITICAL)


# ---------------------------------------------------------------------------
# Nível Produto — Alertas
# ---------------------------------------------------------------------------

class TestProductAlertas:
    def test_peso_nulo(self):
        product = make_valid_product()
        product.weight = None
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "WEIGHT_NULL", Severity.WARNING)

    def test_peso_zero(self):
        product = make_valid_product()
        product.weight = 0
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "WEIGHT_NULL", Severity.WARNING)

    def test_ecommerce_sem_webdata(self):
        product = make_valid_product(is_ecommerce=True)
        product.webData = []
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "WEBDATA_EMPTY", Severity.WARNING)

    def test_ecommerce_webdata_sem_descricao(self):
        product = make_valid_product(is_ecommerce=True)
        product.webData = [WebData(description=None, height=12.0, width=20.0, length=34.0)]
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "WEBDATA_DESC_NULL", Severity.WARNING)

    @pytest.mark.parametrize("dim", ["height", "width", "length"])
    def test_ecommerce_webdata_dimensao_nula(self, dim):
        product = make_valid_product(is_ecommerce=True)
        wd = WebData(description="desc", height=12.0, width=20.0, length=34.0)
        setattr(wd, dim, None)
        product.webData = [wd]
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], f"WEBDATA_{dim.upper()}_NULL", Severity.WARNING)

    def test_nao_ecommerce_sem_webdata_nao_dispara(self):
        product = make_valid_product(is_ecommerce=False)
        product.webData = []
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_no_rule([ref], "WEBDATA_EMPTY")
        assert_no_rule([ref], "WEBDATA_DESC_NULL")


# ---------------------------------------------------------------------------
# Nível Produto — Informativos
# ---------------------------------------------------------------------------

class TestProductInformativos:
    def test_classificacoes_obrigatorias_ausentes(self):
        product = make_valid_product()
        # remove typeCodes 100 e 101
        product.classifications = [
            c for c in product.classifications if c.typeCode not in (100, 101)
        ]
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "MISSING_CLASSIFICATIONS", Severity.INFO)

    def test_todas_classificacoes_presentes_nao_dispara(self):
        product = make_valid_product()
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_no_rule([ref], "MISSING_CLASSIFICATIONS")

    def test_sem_fabricantes(self):
        product = make_valid_product()
        product.manufacturers = []
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "NO_MANUFACTURERS", Severity.INFO)

    def test_produto_ativo_sem_data_inicio_vendas(self):
        product = make_valid_product()
        product.isActive = True
        product.SalesStartDate = None
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "SALES_START_NULL", Severity.INFO)

    def test_produto_inativo_sem_data_nao_dispara(self):
        product = make_valid_product()
        product.isActive = False
        product.SalesStartDate = None
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_no_rule([ref], "SALES_START_NULL")

    def test_sem_instrucoes_conservacao(self):
        product = make_valid_product()
        product.conservationInstructions = []
        ref = make_valid_reference(colors=[make_valid_color(products=[product])])
        assert_rule([ref], "NO_CONSERVATION", Severity.INFO)


# ---------------------------------------------------------------------------
# Múltiplas referências — isolamento
# ---------------------------------------------------------------------------

class TestMultiplasReferencias:
    def test_erro_em_uma_nao_contamina_outra(self):
        ref_boa = make_valid_reference()
        ref_ruim = make_valid_reference()
        ref_ruim.referenceId = 9999
        ref_ruim.ReferenceCode = "000 000 99999"
        ref_ruim.grid = []

        items = validate_references([ref_boa, ref_ruim])
        erros_ref_boa = [i for i in items if i.reference_id == ref_boa.referenceId]
        erros_ref_ruim = [i for i in items if i.reference_id == 9999]

        criticos_boa = [i for i in erros_ref_boa if i.severity == Severity.CRITICAL]
        assert criticos_boa == []
        assert any(i.rule == "GRID_EMPTY" for i in erros_ref_ruim)

    def test_contagem_itens_multiplas_referencias(self):
        refs = [make_valid_reference() for _ in range(5)]
        for ref in refs:
            ref.descriptive = None  # 1 INFO por referência
        items = validate_references(refs)
        infos = [i for i in items if i.rule == "DESCRIPTIVE_NULL"]
        assert len(infos) == 5

    def test_lista_vazia_retorna_lista_vazia(self):
        assert validate_references([]) == []
