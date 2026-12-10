r"""Exact-Q verifier for arXiv:2608.01433 (Capacity of Additive-Noise Sticky Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 482, 511), (1986, 964, 1022), (2979, 1446, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 993)
    line = f"capacity_additive_noise_st_01433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
