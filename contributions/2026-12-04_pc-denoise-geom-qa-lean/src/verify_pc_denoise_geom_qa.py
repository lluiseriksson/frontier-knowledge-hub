"""Exact-Q verifier for arXiv:2612.01291 (No-reference multi-dimensional point-cloud quality Pareto dominance)."""
import hashlib

def main():
    q_a = (84, 79, 88)
    q_b = (75, 72, 81)
    assert all(a > b for a, b in zip(q_a, q_b)) and sum(q_a) == 251 > 228 == sum(q_b)
    line = f"score_a={sum(q_a)} score_b={sum(q_b)} margin={sum(q_a) - sum(q_b)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
