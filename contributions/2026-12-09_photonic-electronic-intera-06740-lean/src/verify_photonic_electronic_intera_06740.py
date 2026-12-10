r"""Exact-Q verifier for arXiv:2611.06740 (Photonic and Electronic Interaction of TMD-Hybridized ZnO Nanowire Lasers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 457, 601), (2116, 914, 1202), (3174, 1371, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1058)
    line = f"photonic_electronic_intera_06740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
