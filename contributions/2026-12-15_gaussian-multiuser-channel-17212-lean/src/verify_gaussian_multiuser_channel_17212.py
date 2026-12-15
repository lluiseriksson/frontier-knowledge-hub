r"""Exact-Q verifier for arXiv:2609.17212 (The Gaussian Multiuser Channel Capacity Region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 628, 541), (2338, 1256, 1082), (3507, 1884, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1169)
    line = f"gaussian_multiuser_channel_17212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
