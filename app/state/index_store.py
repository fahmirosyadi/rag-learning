from llama_index.core import VectorStoreIndex

_index: VectorStoreIndex | None = None


def set_index(index: VectorStoreIndex):
	global _index
	_index = index


def get_index() -> VectorStoreIndex:
	if _index is None:
		raise RuntimeError("Index not initialized")
	return _index