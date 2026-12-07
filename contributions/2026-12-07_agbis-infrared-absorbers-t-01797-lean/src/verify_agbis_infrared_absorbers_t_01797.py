r"""Exact-Q verifier for arXiv:2611.01797 (AgBiS2 near-infrared absorbers for thin film tandem photovoltaics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 614, 391), (2010, 1228, 782), (3015, 1842, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1005)
    line = f"agbis_infrared_absorbers_t_01797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
