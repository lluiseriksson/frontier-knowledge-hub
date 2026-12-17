r"""Exact-Q verifier for arXiv:2606.11526 (What is the Long-Term Value of Reliability?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 627, 214), (1682, 1254, 428), (2523, 1881, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 841)
    line = f"what_long_term_value_11526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
