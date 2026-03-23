import unittest
from unittest.mock import MagicMock, patch

from app.ingestion.chunker import chunk_documents
from app.ingestion.cleaner import clean_text
from app.rag.chain import RAGChain


class TestIngestionQuality(unittest.TestCase):
    def test_clean_text_normalizes_whitespace(self):
        raw = "a\r\n\r\n\r\n  b\t\tc  \n   d  "
        self.assertEqual(clean_text(raw), "a\n\nb c\nd")

    def test_chunk_documents_skips_malformed_doc(self):
        docs = [
            {"text": "good", "source": "s", "title": "t", "type": "txt", "metadata": {}},
            {"text": "bad missing keys"},
        ]
        chunks = chunk_documents(docs, chunk_size=50, chunk_overlap=0)
        self.assertGreaterEqual(len(chunks), 1)
        self.assertTrue(all("source" in c for c in chunks))


class TestRAGChainQuality(unittest.TestCase):
    @patch("app.rag.chain.requests.post")
    def test_ask_validates_ollama_payload(self, post_mock):
        chain = RAGChain.__new__(RAGChain)
        chain.retriever = MagicMock()
        chain.retriever.retrieve.return_value = [{"text": "ctx"}]

        response = MagicMock()
        response.raise_for_status.return_value = None
        response.json.return_value = {"response": "ok"}
        post_mock.return_value = response

        answer = chain.ask("q")
        self.assertEqual(answer, "ok")

    @patch("app.rag.chain.requests.post")
    def test_ask_raises_for_missing_response_field(self, post_mock):
        chain = RAGChain.__new__(RAGChain)
        chain.retriever = MagicMock()
        chain.retriever.retrieve.return_value = [{"text": "ctx"}]

        response = MagicMock()
        response.raise_for_status.return_value = None
        response.json.return_value = {}
        post_mock.return_value = response

        with self.assertRaises(RuntimeError):
            chain.ask("q")


if __name__ == "__main__":
    unittest.main()
