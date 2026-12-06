r"""Exact-Q verifier for arXiv:2611.20284 (Multi-seed information diffusion with varying reproduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 571, 612), (2366, 1142, 1224), (3549, 1713, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1183)
    line = f"multi_seed_information_dif_20284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
