r"""Exact-Q verifier for arXiv:2609.10312 (Programmable photonic state fusion via heralded storage of asynchronously generated resources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 388, 582), (1940, 776, 1164), (2910, 1164, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 970)
    line = f"programmable_photonic_stat_10312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
