from pathlib import Path

from app.core.config import get_settings
from app.db.base import Base
from app.db.session import create_session_factory
from app.services.embeddings import SimpleEmbeddingService
from app.services.ingest import DocumentService
from app.services.memory import MemoryService


def main() -> None:
    settings = get_settings()
    session_factory = create_session_factory(settings)
    Base.metadata.create_all(bind=session_factory.kw["bind"])

    embeddings = SimpleEmbeddingService(dimensions=settings.embedding_dimensions)
    document_service = DocumentService(session_factory=session_factory, embeddings=embeddings)
    memory_service = MemoryService(session_factory=session_factory, embeddings=embeddings)

    rules_path = Path("demo_data/hackathon_rules_excerpt.md")
    document_service.ingest_document(
        user_id="demo",
        project_id="hackathon-demo",
        filename=rules_path.name,
        media_type="text/markdown",
        raw_bytes=rules_path.read_bytes(),
    )
    memory_service.extract_and_store(
        user_id="demo",
        project_id="hackathon-demo",
        session_id="bootstrap",
        messages=Path("demo_data/team_memory_seed.md").read_text(encoding="utf-8").splitlines(),
    )
    print("Demo data loaded.")


if __name__ == "__main__":
    main()

