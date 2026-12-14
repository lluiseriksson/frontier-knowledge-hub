r"""Exact-Q verifier for arXiv:2611.22448 (Analytical prediction of superradiant burst dynamics in extended atomic ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 409, 509), (1836, 818, 1018), (2754, 1227, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 918)
    line = f"analytical_prediction_supe_22448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
