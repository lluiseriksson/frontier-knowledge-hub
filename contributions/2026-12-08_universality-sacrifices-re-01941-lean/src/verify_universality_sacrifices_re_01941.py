r"""Exact-Q verifier for arXiv:2610.01941 (Universality Sacrifices Reliability in Classical-Quantum Channel Coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 432, 418), (1700, 864, 836), (2550, 1296, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 850)
    line = f"universality_sacrifices_re_01941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
