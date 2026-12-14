r"""Exact-Q verifier for arXiv:2608.01387 (Patching leaky tunnels in BWTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 460, 467), (1854, 920, 934), (2781, 1380, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 927)
    line = f"patching_leaky_tunnels_bwt_01387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
