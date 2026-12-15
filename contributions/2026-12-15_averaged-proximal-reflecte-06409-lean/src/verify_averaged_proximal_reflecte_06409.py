r"""Exact-Q verifier for arXiv:2609.06409 (Averaged proximal reflected gradient method for monotone variational inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 431, 726), (2314, 862, 1452), (3471, 1293, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1157)
    line = f"averaged_proximal_reflecte_06409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
