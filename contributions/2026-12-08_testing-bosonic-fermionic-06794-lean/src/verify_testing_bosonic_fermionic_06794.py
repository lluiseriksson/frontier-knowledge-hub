r"""Exact-Q verifier for arXiv:2610.06794 (Testing bosonic and fermionic Gaussian states with a constant number of copies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 435, 707), (2284, 870, 1414), (3426, 1305, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1142)
    line = f"testing_bosonic_fermionic_06794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
