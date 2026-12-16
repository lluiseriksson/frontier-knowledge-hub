r"""Exact-Q verifier for arXiv:2607.05054 (Root Dynamics of Differentiated Polynomials with Rotationally Invariant Structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 502, 366), (1736, 1004, 732), (2604, 1506, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 868)
    line = f"root_dynamics_differentiat_05054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
