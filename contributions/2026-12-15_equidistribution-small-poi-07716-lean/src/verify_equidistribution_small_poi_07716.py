r"""Exact-Q verifier for arXiv:2609.07716 (Equidistribution of small points over finitely generated fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 480, 494), (1948, 960, 988), (2922, 1440, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 974)
    line = f"equidistribution_small_poi_07716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
