from enum import Enum

# tenacity sources:
GroupA = {
    "ELIXIR_OF_IRON": 0.25,
    "MERCURYS_TREADS": 0.3,
    "STERAKS_GAGE": 0.2,
    "WITS_END": 0.2,
    "RUNE_SHARD": 0.1,
    "CHEMTEC_BLIGHT": 0.06,
}
GroupB = {
    "MILIO_R": 0.65,
    "CLEANSE": 0.75,
}
GroupC = {
    "GAREN_W": 0.6,
    "ORNN_BRITTLE": -0.3,
}

def calculate_group_tenacity(sources: list[float]) -> float:
    """
    calculates the combined tenacity of a group
    tenacity formula: (1 - ((1 - p1) * (1 - p2) * ...))
    """
    if not sources:
        return 0.0
    result = 1.0
    for s in sources:
        result *= (1-s)
    result = 1 - result
    return result

def calculate_total_tenacity(group_a: list[float], group_b: list[float], group_c: list[float]) -> float:
    """
    calculates the total tenacity of all groups
    tenacity is capped at 100%
    """
    total = calculate_group_tenacity(group_a) + calculate_group_tenacity(group_b) + calculate_group_tenacity(group_c)
    return min(total, 1.0)
