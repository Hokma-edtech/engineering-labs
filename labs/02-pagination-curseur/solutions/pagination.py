"""Référence : curseur = dernière clé de tri vue, encodée en base64 URL-safe avec une somme de contrôle."""
import base64
import hashlib
import json


def _cle(e: dict) -> tuple[str, int]:
    return (e["cree_le"], int(e["id"]))


def _encoder(cle: tuple[str, int]) -> str:
    corps = json.dumps(list(cle), separators=(",", ":")).encode()
    controle = hashlib.sha256(corps).hexdigest()[:8].encode()
    return base64.urlsafe_b64encode(controle + b"." + corps).decode().rstrip("=")


def _decoder(curseur: str) -> tuple[str, int]:
    try:
        brut = base64.urlsafe_b64decode(curseur + "=" * (-len(curseur) % 4))
        controle, corps = brut.split(b".", 1)
        if hashlib.sha256(corps).hexdigest()[:8].encode() != controle:
            raise ValueError
        date, ident = json.loads(corps)
        return (str(date), int(ident))
    except Exception as exc:  # noqa: BLE001
        raise ValueError("curseur invalide") from exc


def page(elements: list[dict], taille: int, curseur: str | None = None) -> tuple[list[dict], str | None]:
    if taille <= 0:
        raise ValueError("taille positive attendue")
    tries = sorted(elements, key=_cle, reverse=True)
    if curseur:
        apres = _decoder(curseur)
        tries = [e for e in tries if _cle(e) < apres]
    items = tries[:taille]
    suivant = _encoder(_cle(items[-1])) if len(tries) > taille else None
    return items, suivant
