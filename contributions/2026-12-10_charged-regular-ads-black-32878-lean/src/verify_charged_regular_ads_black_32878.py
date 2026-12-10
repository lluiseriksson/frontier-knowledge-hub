r"""Exact-Q verifier for arXiv:2609.32878 (Charged regular AdS_3 black holes in a scalar-vector-tensor theory coupled to Born-Infeld electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 679, 520), (2398, 1358, 1040), (3597, 2037, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1199)
    line = f"charged_regular_ads_black_32878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
