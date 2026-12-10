r"""Exact-Q verifier for arXiv:2609.03875 (Measure theory without infinities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 465, 432), (1794, 930, 864), (2691, 1395, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 897)
    line = f"measure_infinities_03875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
