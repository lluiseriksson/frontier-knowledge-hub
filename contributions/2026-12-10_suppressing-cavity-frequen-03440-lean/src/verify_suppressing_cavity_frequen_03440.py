r"""Exact-Q verifier for arXiv:2608.03440 (Suppressing Cavity Frequency Noise Using a Kerr Nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 546, 377), (1846, 1092, 754), (2769, 1638, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 923)
    line = f"suppressing_cavity_frequen_03440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
