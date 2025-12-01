# app.py
from retriever.rag import rag_answer

# ANSI Colors for Terminal
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"

def main():
    print(f"{CYAN}=========================================={RESET}")
    print(f"{CYAN}   InsightBridge RAG (SQL + Vector)       {RESET}")
    print(f"{CYAN}=========================================={RESET}")
    
    while True:
        try:
            query = input(f"\n{GREEN}User:{RESET} ")
            if query.lower() in ["exit", "quit", "q"]:
                print("Goodbye!")
                break
            
            if not query.strip():
                continue

            # Get Answer
            response = rag_answer(query)
            
            print(f"\n{YELLOW}Bot:{RESET} {response}")
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"\n{YELLOW}Error:{RESET} {e}")

if __name__ == "__main__":
    main()