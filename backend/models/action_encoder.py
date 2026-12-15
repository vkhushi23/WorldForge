from typing import Dict


class ActionEncoder:
    ACTION_MAP: Dict[str, Dict[str, object]] = {
        "MOVE_FORWARD": {
            "id": 0,
            "key": "W",
            "vector": [1.0, 0.0, 0.0, 0.0],
            "instruction": "Move forward into the scene with natural depth progression",
        },
        "MOVE_BACKWARD": {
            "id": 1,
            "key": "S",
            "vector": [0.0, 1.0, 0.0, 0.0],
            "instruction": "Step backward to widen the spatial field of view",
        },
        "TURN_LEFT": {
            "id": 2,
            "key": "A",
            "vector": [0.0, 0.0, 1.0, 0.0],
            "instruction": "Pan and turn camera left across the environment",
        },
        "TURN_RIGHT": {
            "id": 3,
            "key": "D",
            "vector": [0.0, 0.0, 0.0, 1.0],
            "instruction": "Pan and turn camera right across the environment",
        },
    }

    def encode(self, action_name: str) -> Dict[str, object]:
        if action_name not in self.ACTION_MAP:
            raise ValueError(f"Unsupported action: {action_name}")
        data = self.ACTION_MAP[action_name]
        return {
            "action": action_name,
            "id": data["id"],
            "key": data["key"],
            "vector": list(data["vector"]) if isinstance(data["vector"], list) else data["vector"],
            "instruction": data["instruction"],
        }