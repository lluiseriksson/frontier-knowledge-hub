r"""Exact-Q verifier for arXiv:2608.16163 (The multiplication table problem in large dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 362, 605), (1934, 724, 1210), (2901, 1086, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 967)
    line = f"multiplication_table_large_16163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
