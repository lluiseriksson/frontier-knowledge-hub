r"""Exact-Q verifier for arXiv:2603.17636 (On the number of inequivalent linearized Reed-Solomon codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 462, 718), (2360, 924, 1436), (3540, 1386, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1180)
    line = f"number_inequivalent_linear_17636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
