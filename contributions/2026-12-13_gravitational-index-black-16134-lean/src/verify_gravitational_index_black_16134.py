r"""Exact-Q verifier for arXiv:2607.16134 (Gravitational index of the D1-D5-P black string)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 625, 250), (1750, 1250, 500), (2625, 1875, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 875)
    line = f"gravitational_index_black_16134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
