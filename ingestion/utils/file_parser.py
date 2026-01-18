def parse_doc_metadata(filename: str):
    name = filename.replace(".pdf", "")
    parts = name.split("_")
    version = parts[-1]
    doc_id = "_".join(parts[:-1]).upper()
    return doc_id, version
