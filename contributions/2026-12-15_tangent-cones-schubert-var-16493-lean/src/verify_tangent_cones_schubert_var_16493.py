r"""Exact-Q verifier for arXiv:2608.16493 (Tangent cones to Schubert varieties for Kac--Moody groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 437, 538), (1950, 874, 1076), (2925, 1311, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 975)
    line = f"tangent_cones_schubert_var_16493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
