from typing import Dict, Any, List


def data_string_to_bytes(data: str) -> bytes:
    """
    Convertit une chaîne hexadécimale du type
    '01 0A FF 3C' en bytes Python.
    """
    if not isinstance(data, str) or not data.strip():
        return b""

    hex_values = data.strip().split()
    return bytes(int(byte, 16) for byte in hex_values)


def normalize_can_id(can_id: str) -> int:
    """
    Convertit un can_id texte en entier.
    Exemple : '0x000001da' -> 474
    """
    if isinstance(can_id, str):
        return int(can_id, 16)
    return int(can_id)


def decode_frame_with_dbc(can_id: str, data: str, dbc_db) -> Dict[str, Any]:
    """
    Décode une trame CAN avec le DBC réel.
    """
    frame_id = normalize_can_id(can_id)
    payload = data_string_to_bytes(data)

    try:
        message = dbc_db.get_message_by_frame_id(frame_id)
    except KeyError:
        return {
            "can_id": can_id,
            "decoded": False,
            "reason": "ID non trouvé dans le DBC"
        }

    try:
        decoded_signals = message.decode(payload)
    except Exception as e:
        return {
            "can_id": can_id,
            "message_name": message.name,
            "decoded": False,
            "reason": f"Erreur de décodage : {e}"
        }

    return {
        "can_id": can_id,
        "message_name": message.name,
        "decoded": True,
        "signals": decoded_signals
    }


def format_decoded_result(result: Dict[str, Any]) -> str:
    """
    Retourne une chaîne lisible pour affichage terminal.
    """
    if not result["decoded"]:
        return f"Non décodé : {result.get('reason', 'raison inconnue')}"

    lines = [f"Message : {result['message_name']}"]
    for signal_name, signal_value in result["signals"].items():
        lines.append(f"  - {signal_name} = {signal_value}")

    return "\n".join(lines)