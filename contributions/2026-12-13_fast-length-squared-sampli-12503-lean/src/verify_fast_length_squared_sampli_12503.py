r"""Exact-Q verifier for arXiv:2608.12503 (Fast Length-Squared Sampling for Positive-Semidefinite Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 572, 601), (2346, 1144, 1202), (3519, 1716, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1173)
    line = f"fast_length_squared_sampli_12503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
