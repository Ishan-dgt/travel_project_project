cache_memory = {}

def cache_get(key):
    return cache_memory.get(key)

def cache_set(key, value):
    cache_memory[key] = value
