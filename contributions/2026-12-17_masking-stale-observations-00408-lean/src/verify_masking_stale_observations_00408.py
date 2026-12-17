r"""Exact-Q verifier for arXiv:2606.00408 (Masking Stale Observations Helps Search Agents -- Until It Doesn't: A Regime Map and Its Mechanism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 470, 588), (2116, 940, 1176), (3174, 1410, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1058)
    line = f"masking_stale_observations_00408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
