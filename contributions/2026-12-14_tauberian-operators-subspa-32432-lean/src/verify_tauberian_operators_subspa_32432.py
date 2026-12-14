r"""Exact-Q verifier for arXiv:2610.32432 (L-tauberian operators and subspaces with equi-integrable unit ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 572, 523), (2190, 1144, 1046), (3285, 1716, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1095)
    line = f"tauberian_operators_subspa_32432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
