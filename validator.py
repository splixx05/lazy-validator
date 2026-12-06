import sys
from pathlib import Path

from lxml import etree

BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
SCHEMA_DIR = BASE_DIR / "schemas"

SCHEMAS = {
    "camt.053 V04": "camt053V4.xsd",
    "camt.053 V08": "camt053V8.xsd",
    "pain.001 V09": "pain001V9.xsd",
}

# Load and compile schemas once
_COMPILED_SCHEMAS = {}


def get_schema(schema_name: str) -> etree.XMLSchema:
    """Return a compiled schema, loading it only when needed."""

    if schema_name not in SCHEMAS:
        raise ValueError(f"Unknown schema: {schema_name}")

    if schema_name not in _COMPILED_SCHEMAS:
        schema_file = SCHEMA_DIR / SCHEMAS[schema_name]
        schema_doc = etree.parse(str(schema_file))
        _COMPILED_SCHEMAS[schema_name] = etree.XMLSchema(schema_doc)

    return _COMPILED_SCHEMAS[schema_name]


def validate_xml(xml_file: Path, schema_name: str) -> bool:
    """Validate an XML file against the selected XSD schema."""

    schema = get_schema(schema_name)
    xml_doc = etree.parse(str(xml_file))

    schema.assertValid(xml_doc)

    return True
