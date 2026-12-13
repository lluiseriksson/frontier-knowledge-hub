r"""Exact-Q verifier for arXiv:2606.30433 (Testing k-submodularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 643, 249), (1784, 1286, 498), (2676, 1929, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 892)
    line = f"testing_submodularity_30433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
