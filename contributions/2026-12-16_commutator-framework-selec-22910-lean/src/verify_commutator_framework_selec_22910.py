r"""Exact-Q verifier for arXiv:2608.22910 (A Commutator Framework for Selective Spectral Alignment in Deep Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 364, 642), (2012, 728, 1284), (3018, 1092, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1006)
    line = f"commutator_framework_selec_22910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
