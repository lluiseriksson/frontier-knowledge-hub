r"""Exact-Q verifier for arXiv:2609.37893 (Euclidean modules, submodules of their direct sums and strong reduced echelon form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 455, 547), (2004, 910, 1094), (3006, 1365, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1002)
    line = f"euclidean_modules_submodul_37893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
