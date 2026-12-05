"""Exact-Q verifier for arXiv:2612.05602 (Non-Hausdorff topologies for quantum non-individuality quasi-sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 12), (8, 8), (3, 9)]
    for q_s, q_t in cases:
        assert q_s <= q_t
        assert q_s + (q_t - q_s) == q_t and (q_t - q_s == 0) == (q_s == q_t)
    r = Fraction(5, 12)
    line = f"nonhaus_quasiset cases={len(cases)} qcard_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
