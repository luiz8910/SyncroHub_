from domain.entities.produto import Color, Product, Reference
from domain.entities.validation import Severity, ValidationItem

REQUIRED_CLASSIFICATION_TYPE_CODES = {100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 112}


def _item(ref: Reference, field: str, rule: str, severity: Severity, message: str,
          color: Color | None = None, product: Product | None = None,
          value: str | None = None) -> ValidationItem:
    return ValidationItem(
        reference_code=ref.ReferenceCode,
        reference_id=ref.referenceId,
        reference_name=ref.name,
        product_code=product.code if product else None,
        product_sku=product.sku if product else None,
        color_name=color.name if color else None,
        field=field,
        rule=rule,
        severity=severity,
        message=message,
        value=value,
    )


def _validate_reference(ref: Reference) -> list[ValidationItem]:
    issues: list[ValidationItem] = []

    if not ref.grid:
        issues.append(_item(ref, "grid", "GRID_EMPTY", Severity.CRITICAL, "Referência sem grade de tamanhos"))

    if not ref.colors:
        issues.append(_item(ref, "colors", "COLORS_EMPTY", Severity.CRITICAL, "Referência sem cores cadastradas"))

    for fname in ("packWeight", "packHeight", "packWidth", "packLength"):
        if getattr(ref, fname) is None:
            issues.append(_item(ref, fname, f"{fname.upper()}_NULL", Severity.WARNING,
                                f"Dimensão de embalagem '{fname}' não preenchida"))

    for fname in ("weight", "height", "width", "length"):
        val = getattr(ref, fname)
        if val is None or val == 0:
            issues.append(_item(ref, fname, f"{fname.upper()}_NULL", Severity.WARNING,
                                f"Dimensão '{fname}' não preenchida ou zero", value=str(val)))

    if not any(d.typeCode == 1 for d in ref.details):
        issues.append(_item(ref, "details", "DETAILS_NO_DESCRIPTION", Severity.WARNING,
                            "Sem detalhe do tipo 'Descrição' (typeCode=1)"))

    if not any(d.typeCode == 4 for d in ref.details):
        issues.append(_item(ref, "details", "DETAILS_NO_TAGS", Severity.WARNING,
                            "Sem detalhe do tipo 'Tags' (typeCode=4)"))

    if not any(c.type == 1 for c in ref.referenceCategories):
        issues.append(_item(ref, "referenceCategories", "NO_MAIN_CATEGORY", Severity.WARNING,
                            "Sem categoria principal (type=1)"))

    if not ref.descriptive:
        issues.append(_item(ref, "descriptive", "DESCRIPTIVE_NULL", Severity.INFO,
                            "Campo 'descriptive' (aviso ao cliente) não preenchido"))

    if not ref.composition:
        issues.append(_item(ref, "composition", "COMPOSITION_EMPTY", Severity.INFO,
                            "Composição do produto não preenchida"))

    return issues


def _validate_product(product: Product, color: Color, ref: Reference) -> list[ValidationItem]:
    issues: list[ValidationItem] = []

    if not product.ncm:
        issues.append(_item(ref, "ncm", "NCM_NULL", Severity.CRITICAL, "NCM não preenchido",
                            color=color, product=product))
    elif len(product.ncm.replace(".", "")) != 8:
        issues.append(_item(ref, "ncm", "NCM_INVALID", Severity.CRITICAL,
                            "NCM inválido — deve ter 8 dígitos",
                            color=color, product=product, value=product.ncm))

    if product.cst is None:
        issues.append(_item(ref, "cst", "CST_NULL", Severity.CRITICAL, "CST não preenchido",
                            color=color, product=product))

    has_st = any(c.typeCode == 111 and c.code == "1" for c in product.classifications)
    if has_st and not product.cest:
        issues.append(_item(ref, "cest", "CEST_NULL_WITH_ST", Severity.CRITICAL,
                            "Produto com ST (typeCode=111) sem CEST preenchido",
                            color=color, product=product))

    if not product.measuredUnit:
        issues.append(_item(ref, "measuredUnit", "MEASURED_UNIT_NULL", Severity.CRITICAL,
                            "Unidade de medida não preenchida", color=color, product=product))

    main_codes = [bc for bc in product.barCodes if bc.isMainCode]
    if not main_codes:
        issues.append(_item(ref, "barCodes", "NO_MAIN_BARCODE", Severity.CRITICAL,
                            "Nenhum código de barras principal (isMainCode=true)",
                            color=color, product=product))
    else:
        for bc in main_codes:
            if len(bc.code) != 13:
                issues.append(_item(ref, "barCodes", "BARCODE_INVALID_EAN13", Severity.CRITICAL,
                                    "Código de barras principal não é EAN-13 (13 dígitos)",
                                    color=color, product=product, value=bc.code))

    if not any(s.isDefault for s in product.suppliers):
        issues.append(_item(ref, "suppliers", "NO_DEFAULT_SUPPLIER", Severity.CRITICAL,
                            "Nenhum fornecedor padrão (isDefault=true)",
                            color=color, product=product))

    if not product.weight or product.weight == 0:
        issues.append(_item(ref, "weight", "WEIGHT_NULL", Severity.WARNING,
                            "Peso do produto não preenchido ou zero",
                            color=color, product=product, value=str(product.weight)))

    is_ecommerce = any(c.typeCode == 113 and c.code == "1" for c in product.classifications)
    if is_ecommerce:
        if not product.webData:
            issues.append(_item(ref, "webData", "WEBDATA_EMPTY", Severity.WARNING,
                                "Produto e-commerce sem webData", color=color, product=product))
        else:
            for wd in product.webData:
                if not wd.description:
                    issues.append(_item(ref, "webData.description", "WEBDATA_DESC_NULL", Severity.WARNING,
                                        "Produto e-commerce sem descrição no webData",
                                        color=color, product=product))
                for dim in ("height", "width", "length"):
                    if getattr(wd, dim) is None:
                        issues.append(_item(ref, f"webData.{dim}", f"WEBDATA_{dim.upper()}_NULL",
                                            Severity.WARNING,
                                            f"Produto e-commerce com '{dim}' nulo no webData",
                                            color=color, product=product))

    existing_type_codes = {c.typeCode for c in product.classifications}
    missing = REQUIRED_CLASSIFICATION_TYPE_CODES - existing_type_codes
    if missing:
        issues.append(_item(ref, "classifications", "MISSING_CLASSIFICATIONS", Severity.INFO,
                            f"Classificações ausentes: typeCodes {sorted(missing)}",
                            color=color, product=product, value=str(sorted(missing))))

    if not product.manufacturers:
        issues.append(_item(ref, "manufacturers", "NO_MANUFACTURERS", Severity.INFO,
                            "Nenhum fabricante cadastrado", color=color, product=product))

    if product.isActive and not product.SalesStartDate:
        issues.append(_item(ref, "SalesStartDate", "SALES_START_NULL", Severity.INFO,
                            "Produto ativo sem data de início de vendas",
                            color=color, product=product))

    if not product.conservationInstructions:
        issues.append(_item(ref, "conservationInstructions", "NO_CONSERVATION", Severity.INFO,
                            "Sem instruções de conservação", color=color, product=product))

    return issues


def validate_references(references: list[Reference]) -> list[ValidationItem]:
    all_issues: list[ValidationItem] = []
    for ref in references:
        all_issues.extend(_validate_reference(ref))
        for color in ref.colors:
            for product in color.products:
                all_issues.extend(_validate_product(product, color, ref))
    return all_issues
