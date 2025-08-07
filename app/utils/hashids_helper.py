from hashids import Hashids
import config

hashids = Hashids(salt=config.HASHID_SALT, min_length=6)


def encode_id(id: int) -> str:
    return hashids.encode(id)


def decode_hash(hashid: str) -> int | None:
    decoded = hashids.decode(hashid)
    if decoded:
        return decoded[0]
    return None
