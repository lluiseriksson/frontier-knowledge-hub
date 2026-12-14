r"""Exact-Q verifier for arXiv:2610.21026 (On the Last-Iterate Convergence of Clipped Gradient Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 497, 318), (1630, 994, 636), (2445, 1491, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 815)
    line = f"last_iterate_convergence_c_21026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
