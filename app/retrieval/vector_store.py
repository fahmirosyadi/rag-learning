from llama_index.core import VectorStoreIndex
from llama_index.core.schema import BaseNode


def build_index(nodes: list[BaseNode], embed_model):
    """
    Build an in-memory vector index from document nodes.
    """
    index = VectorStoreIndex(
        nodes,
        embed_model=embed_model,
    )
    return index