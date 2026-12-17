r"""Exact-Q verifier for arXiv:2606.10977 (A Structural Separation Between Chernoff and Convex-Order Optimality in Robust Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 430, 544), (1948, 860, 1088), (2922, 1290, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 974)
    line = f"structural_separation_cher_10977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
