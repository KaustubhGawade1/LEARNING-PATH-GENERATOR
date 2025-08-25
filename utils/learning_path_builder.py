# utils/learning_path_builder.py
def build_learning_path(resources):
    return [f"Step {i+1}: {r['title']}" for i, r in enumerate(resources)]
