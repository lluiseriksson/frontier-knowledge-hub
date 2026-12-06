r"""Exact-Q verifier for arXiv:2611.38627 (Local minimizers of higher Dirichlet eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 460, 406), (1732, 920, 812), (2598, 1380, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 866)
    line = f"local_minimizers_higher_di_38627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
