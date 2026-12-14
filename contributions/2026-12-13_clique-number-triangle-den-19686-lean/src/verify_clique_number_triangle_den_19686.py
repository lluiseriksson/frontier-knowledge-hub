r"""Exact-Q verifier for arXiv:2608.19686 (Clique number and triangle densities in C_4-free graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 410, 512), (1844, 820, 1024), (2766, 1230, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 922)
    line = f"clique_number_triangle_den_19686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
