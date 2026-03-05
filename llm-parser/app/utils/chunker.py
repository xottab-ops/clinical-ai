from typing import List

class TextChunker:
    def __init__(self, max_chunk_size: int = 3500):
        self.max_chunk_size = max_chunk_size

    def split(self, text: str) -> List[str]:
        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
        chunks = []
        current = []
        current_size = 0

        for p in paragraphs:
            if len(p) > self.max_chunk_size:
                if current:
                    chunks.append("\n\n".join(current))
                    current, current_size = [], 0
                for i in range(0, len(p), self.max_chunk_size):
                    chunks.append(p[i:i + self.max_chunk_size])
                continue
            if current_size + len(p) > self.max_chunk_size:
                chunks.append("\n\n".join(current))
                current, current_size = [p], len(p)
            else:
                current.append(p)
                current_size += len(p)

        if current:
            chunks.append("\n\n".join(current))
        return chunks