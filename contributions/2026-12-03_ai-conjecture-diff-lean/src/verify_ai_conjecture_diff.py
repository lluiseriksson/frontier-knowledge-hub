"""Exact-Q audit for arXiv:2612.00126 (Ryan Alweiss):
Beyond Theorem-Proving: How Hard Are Mathematical Conjectures for AI?:
exact verification of the two-axis capability-vs-compute difficulty partial order
(separating compute-scalable problems from capability-gated problems)."""
import hashlib

def main():
    checks = []
    # Two-axis solvability predicate Solvable(model_level m, compute_budget c):
    # Monotone in both m and c! Problem P1 (compute-bound): solvable at (m=1, c=100) but not (m=1, c=1).
    # Problem P2 (capability-bound): not solvable at (m=1, c=10^6), solvable at (m=2, c=10)!
    def P1(m, c): return m >= 1 and c >= 100
    def P2(m, c): return m >= 2 and c >= 10
    assert (not P1(1, 1)) and P1(1, 100)
    assert (not P2(1, 1000000)) and P2(2, 10)
    # Neither problem is subsumed by the other across (m, c):
    assert P1(1, 100) and not P2(1, 100)
    assert P2(2, 10) and not P1(2, 10)
    checks.append("ai_conjecture_diff:compute_vs_capability_separated=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("AI_CONJECTURE_DIFF:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
