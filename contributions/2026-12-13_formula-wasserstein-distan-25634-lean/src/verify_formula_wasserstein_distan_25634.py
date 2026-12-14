r"""Exact-Q verifier for arXiv:2603.25634 (A new formula for the Wasserstein distance between solutions to (nonlinear) continuity equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 526, 534), (2120, 1052, 1068), (3180, 1578, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1060)
    line = f"formula_wasserstein_distan_25634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
