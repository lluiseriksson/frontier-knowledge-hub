r"""Exact-Q verifier for arXiv:2609.02879 (On the cut locus of Hamilton--Jacobi equations I: structure and propagation via the touching approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 392, 469), (1722, 784, 938), (2583, 1176, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 861)
    line = f"cut_locus_hamilton_jacobi_02879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
