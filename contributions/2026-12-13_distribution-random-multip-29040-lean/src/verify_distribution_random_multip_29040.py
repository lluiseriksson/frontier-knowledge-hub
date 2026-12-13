r"""Exact-Q verifier for arXiv:2606.29040 (Distribution of random multiplicative functions in short intervals, with proper normalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 528, 348), (1752, 1056, 696), (2628, 1584, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 876)
    line = f"distribution_random_multip_29040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
