from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models.knowledge_base import KnowledgeBase
from app.rag.emmbeding import embed_batch
from app.rag.chunk import chunk_text

async def ingest_document(
    text: str,
    category: str = "faq",
    source: str = "",
    batch_size: int = 20,
) -> int:
    """Proses satu dokumen: chunk → embed → simpan. Return jumlah chunk."""
    chunks = chunk_text(text)
    if not chunks:
        return 0

    db: Session = SessionLocal()
    total_inserted = 0

    try:
        # Proses per batch agar tidak hit rate limit OpenAI
        for i in range(0, len(chunks), batch_size):
            batch = chunks[i : i + batch_size]
            embeddings = embed_batch(batch)

            rows = [
                KnowledgeBase(
                    content=chunk,
                    category=category,
                    source=source,
                    embedding=embedding,
                    metadata={"chunk_index": i + j, "total_chunks": len(chunks)},
                )
                for j, (chunk, embedding) in enumerate(zip(batch, embeddings))
            ]
            db.add_all(rows)
            db.commit()
            total_inserted += len(rows)

            print(f"  Ingested batch {i // batch_size + 1}: {len(rows)} chunks")

    finally:
        db.close()

    return total_inserted


async def ingest_file(filepath: str, category: str = "faq") -> None:
    """Helper: baca file teks lalu ingest."""
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    print(f"Ingesting: {filepath}")
    n = await ingest_document(text, category=category, source=filepath)
    print(f"Done: {n} chunks inserted\n")