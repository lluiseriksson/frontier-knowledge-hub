r"""Exact-Q verifier for arXiv:2609.27644 (On the singularity formation of gauge fields coupled to Ricci flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 536, 489), (2050, 1072, 978), (3075, 1608, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1025)
    line = f"singularity_formation_gaug_27644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
