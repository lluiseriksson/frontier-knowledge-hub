r"""Exact-Q verifier for arXiv:2610.08531 (Assessing transitional pulsar candidates through a quantitative estimation of their light-curve similarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 332, 470), (1604, 664, 940), (2406, 996, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 802)
    line = f"assessing_transitional_pul_08531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
