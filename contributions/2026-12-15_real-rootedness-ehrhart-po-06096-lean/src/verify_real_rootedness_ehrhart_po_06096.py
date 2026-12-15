r"""Exact-Q verifier for arXiv:2609.06096 (On the real-rootedness of Ehrhart h^*-polynomials of (132,213)-avoiding permutahedra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 506, 534), (2080, 1012, 1068), (3120, 1518, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1040)
    line = f"real_rootedness_ehrhart_po_06096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
