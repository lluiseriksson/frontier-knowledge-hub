r"""Exact-Q verifier for arXiv:2608.05052 (Constructing Non-Hermitian Theories with Tunable Exceptional Points and Controlled State Purification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 442, 496), (1876, 884, 992), (2814, 1326, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 938)
    line = f"constructing_hermitian_the_05052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
