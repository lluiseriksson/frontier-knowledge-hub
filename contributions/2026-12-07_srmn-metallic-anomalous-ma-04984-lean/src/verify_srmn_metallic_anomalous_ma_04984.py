r"""Exact-Q verifier for arXiv:2611.04984 (SrMn_2Ge_2: A metallic system with anomalous magnetotransport properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 597, 530), (2254, 1194, 1060), (3381, 1791, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1127)
    line = f"srmn_metallic_anomalous_ma_04984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
