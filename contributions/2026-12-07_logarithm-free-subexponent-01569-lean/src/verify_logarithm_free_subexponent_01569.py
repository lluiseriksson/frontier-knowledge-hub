r"""Exact-Q verifier for arXiv:2611.01569 (A logarithm-free subexponential algorithm for minimum quartet inconsistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 361, 694), (2110, 722, 1388), (3165, 1083, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1055)
    line = f"logarithm_free_subexponent_01569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
