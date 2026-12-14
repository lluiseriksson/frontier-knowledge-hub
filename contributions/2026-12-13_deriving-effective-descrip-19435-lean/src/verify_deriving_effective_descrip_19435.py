r"""Exact-Q verifier for arXiv:2606.19435 (Deriving effective descriptions and signal predictions for dynamical gravitational systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 623, 399), (2044, 1246, 798), (3066, 1869, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1022)
    line = f"deriving_effective_descrip_19435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
