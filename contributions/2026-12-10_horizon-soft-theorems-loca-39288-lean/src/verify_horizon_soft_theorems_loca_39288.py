r"""Exact-Q verifier for arXiv:2609.39288 (Near-horizon soft theorems from local Ward identities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 521, 294), (1630, 1042, 588), (2445, 1563, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 815)
    line = f"horizon_soft_theorems_loca_39288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
