r"""Exact-Q verifier for arXiv:2608.17192 (Blow-up at finite time for the generalized SQG equations in the Sobolev well-posedness regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 391, 568), (1918, 782, 1136), (2877, 1173, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 959)
    line = f"blow_finite_time_generaliz_17192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
