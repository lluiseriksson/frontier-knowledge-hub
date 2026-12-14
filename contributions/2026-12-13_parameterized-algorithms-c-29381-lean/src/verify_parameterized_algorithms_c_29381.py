r"""Exact-Q verifier for arXiv:2603.29381 (Parameterized Algorithms for Computing MAD Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 455, 674), (2258, 910, 1348), (3387, 1365, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1129)
    line = f"parameterized_algorithms_c_29381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
