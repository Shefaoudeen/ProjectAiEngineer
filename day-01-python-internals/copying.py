import copy

original = {"name": "Enterprise AI", "config": {"models": ["model-a", "model-b"]}}

shallow = copy.copy(original)
deep = copy.deepcopy(original)

shallow["config"]["models"].append("model-c")

print("Original:", original)
print("Shallow:", shallow)
print("Deep:", deep)
