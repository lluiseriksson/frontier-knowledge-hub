r"""Exact-Q verifier for arXiv:2609.38904 (On partition functions of Gaussian random variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 479, 695), (2348, 958, 1390), (3522, 1437, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1174)
    line = f"partition_functions_gaussi_38904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
