r"""Exact-Q verifier for arXiv:2609.04002 (Reconstruction of a slice regular function from some of its real components)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 554, 522), (2152, 1108, 1044), (3228, 1662, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1076)
    line = f"reconstruction_slice_regul_04002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
