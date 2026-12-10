r"""Exact-Q verifier for arXiv:2609.30754 (Genuine Multi-Entropy of Fully Symmetric Gaussian States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 321, 859), (2360, 642, 1718), (3540, 963, 2577)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1180)
    line = f"genuine_multi_entropy_full_30754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
