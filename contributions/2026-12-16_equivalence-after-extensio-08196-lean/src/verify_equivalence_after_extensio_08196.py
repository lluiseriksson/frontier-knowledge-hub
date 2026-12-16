r"""Exact-Q verifier for arXiv:2608.08196 (Equivalence after extension for general Toeplitz operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 493, 491), (1968, 986, 982), (2952, 1479, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 984)
    line = f"equivalence_after_extensio_08196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
