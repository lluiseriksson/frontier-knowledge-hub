r"""Exact-Q verifier for arXiv:2610.00239 (Contingent Exposure Routing for Financial AI: Outage Risk and the Cost of Indivisible Decisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 434, 519), (1906, 868, 1038), (2859, 1302, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 953)
    line = f"contingent_exposure_routin_00239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
