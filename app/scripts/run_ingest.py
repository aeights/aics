import asyncio
from app.rag.ingest import ingest_file

async def main():
    await ingest_file("app/docs/faq.txt", category="faq")

if __name__ == "__main__":
    asyncio.run(main())