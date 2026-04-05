# simple in-memory store (per thread)
MEMORY_STORE = {}


def get_memory(thread_id: str) -> dict:
    return MEMORY_STORE.get(thread_id, {})


def set_memory(thread_id: str, data: dict):
    MEMORY_STORE[thread_id] = data


def clear_memory(thread_id: str):
    if thread_id in MEMORY_STORE:
        del MEMORY_STORE[thread_id]