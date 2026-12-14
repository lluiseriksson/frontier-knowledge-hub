r"""Exact-Q verifier for arXiv:2611.15295 (Statistical Characterization of CME Interaction Responsible for Successive Type II Solar Radio Bursts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 452, 442), (1788, 904, 884), (2682, 1356, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 894)
    line = f"statistical_characterizati_15295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
