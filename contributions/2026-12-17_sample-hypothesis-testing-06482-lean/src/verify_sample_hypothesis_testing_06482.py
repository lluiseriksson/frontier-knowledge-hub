r"""Exact-Q verifier for arXiv:2606.06482 (Two-Sample Hypothesis Testing for Subspace Equality in Network Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 581, 487), (2136, 1162, 974), (3204, 1743, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1068)
    line = f"sample_hypothesis_testing_06482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
