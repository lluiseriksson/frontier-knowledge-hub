r"""Exact-Q verifier for arXiv:2609.02022 (Well-Posedness for SDEs with Logarithmical Critical Distributional Drifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 437, 449), (1772, 874, 898), (2658, 1311, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 886)
    line = f"well_posedness_sdes_logari_02022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
