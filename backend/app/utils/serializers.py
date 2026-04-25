from typing import Any, Dict, List


def serialize_mongo(document: Dict[str, Any]) -> Dict[str, Any]:
    serialized = {**document}
    serialized["_id"] = str(serialized["_id"])
    return serialized


def serialize_many(documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return [serialize_mongo(document) for document in documents]
