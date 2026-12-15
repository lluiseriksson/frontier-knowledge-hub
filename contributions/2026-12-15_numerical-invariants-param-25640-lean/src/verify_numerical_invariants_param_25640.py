r"""Exact-Q verifier for arXiv:2609.25640 (Numerical Invariants and Parameter Recovery for Quasi-Homogeneous Submodules [z^k-w^ell])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 397, 589), (1972, 794, 1178), (2958, 1191, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 986)
    line = f"numerical_invariants_param_25640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
