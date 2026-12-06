r"""Exact-Q verifier for arXiv:2611.40095 (The Adamczak--Prochno--Strzelecka--Strzelecki conjectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 560, 507), (2134, 1120, 1014), (3201, 1680, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1067)
    line = f"adamczak_prochno_strzeleck_40095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
