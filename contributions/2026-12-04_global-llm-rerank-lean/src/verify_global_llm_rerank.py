"""Exact-Q verifier for arXiv:2612.02056 (Global-preference LLM reranking pairwise-comparison step count identity)."""
import hashlib

def main():
    k = 12
    p_k = k * (k - 1) // 2
    p_next = (k + 1) * k // 2
    assert p_k == 66 and p_next == 78 == p_k + k
    line = f"docs={k} pairs={p_k} next_pairs={p_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
