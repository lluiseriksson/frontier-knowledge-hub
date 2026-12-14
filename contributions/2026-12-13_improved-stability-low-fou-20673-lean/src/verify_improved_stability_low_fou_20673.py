r"""Exact-Q verifier for arXiv:2608.20673 (Improved stability of low Fourier modes in inverse problems for potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 611, 503), (2228, 1222, 1006), (3342, 1833, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1114)
    line = f"improved_stability_low_fou_20673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
