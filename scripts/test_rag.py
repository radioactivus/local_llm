from app.rag.chain import RAGChain


def main():
    rag = RAGChain()

    question = "what are some characteristics of the UDS?"

    answer = rag.ask(question)

    print("\n=== ANSWER ===\n")
    print(answer)


if __name__ == "__main__":
    main()