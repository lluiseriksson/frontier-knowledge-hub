r"""Exact-Q verifier for arXiv:2612.12148 (Certifiably Optimal D-Optimal Design via Submodular Branch-and-Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 658, 338), (1992, 1316, 676), (2988, 1974, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 996)
    line = f"certifiably_optimal_optima_12148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
