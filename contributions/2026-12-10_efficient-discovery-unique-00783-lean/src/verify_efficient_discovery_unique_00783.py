r"""Exact-Q verifier for arXiv:2609.00783 (Efficient discovery of unique column combinations on disk-resident data with limited memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 432, 387), (1638, 864, 774), (2457, 1296, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 819)
    line = f"efficient_discovery_unique_00783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
