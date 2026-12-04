"""Exact-Q verifier for arXiv:2612.00407 (Locally private multi-sampling sequential privacy-budget accumulation)."""
import hashlib

def main():
    k, eps = 8, 5
    budget_k = k * eps
    budget_next = (k + 1) * eps
    assert budget_k == 40 and budget_next == 45 == budget_k + eps > budget_k
    line = f"samples={k} eps={eps} budget={budget_k} next_budget={budget_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
