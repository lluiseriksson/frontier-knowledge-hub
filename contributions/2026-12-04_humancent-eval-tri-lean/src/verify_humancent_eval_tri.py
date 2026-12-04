"""Exact-Q verifier for arXiv:2612.01089 (Human-centered LLM evaluation tri-axis composite score dominance)."""
import hashlib

def main():
    a = (82, 79, 85)
    b = (74, 71, 78)
    assert sum(b) == 223 < 246 == sum(a)
    line = f"model_a_sum={sum(a)} model_b_sum={sum(b)} gap={sum(a) - sum(b)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
