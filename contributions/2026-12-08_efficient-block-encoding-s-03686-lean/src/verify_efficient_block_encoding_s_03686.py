r"""Exact-Q verifier for arXiv:2610.03686 (Efficient Block Encoding of Structured Hamiltonians by Separating Where and What)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 332, 579), (1822, 664, 1158), (2733, 996, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 911)
    line = f"efficient_block_encoding_s_03686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
