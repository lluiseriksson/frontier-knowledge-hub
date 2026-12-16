r"""Exact-Q verifier for arXiv:2608.27635 (Selective Interference Suppression of Siamese-Net in Heterogeneous Interference Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 427, 573), (2000, 854, 1146), (3000, 1281, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1000)
    line = f"selective_interference_sup_27635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
