def split_text( text: str, chunk_size: int, overlap: int,) -> list[str]:

    if not chunk_size > overlap >= 0:
        raise ValueError("Chunk size great then overlap")

    start_pos = 0
    chunks = []

    if 0 < len(text) <= chunk_size:
        chunks.append(text)
        return chunks

    while start_pos < len(text) - overlap :
        chunks.append(text[start_pos : start_pos + chunk_size])

        start_pos += chunk_size - overlap

    return chunks

text = ""

print(split_text(text=text, chunk_size=2, overlap=1))
