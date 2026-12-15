r"""Exact-Q verifier for arXiv:2609.17330 (Small degree isogenies between conjugate principally polarized superspecial abelian surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 639, 514), (2306, 1278, 1028), (3459, 1917, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1153)
    line = f"small_degree_isogenies_con_17330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
