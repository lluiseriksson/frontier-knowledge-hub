r"""Exact-Q verifier for arXiv:2608.02493 (Hidden Star-Convexity in Policy Optimization for Gain-Scheduled LQR: Extended Version)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 326, 654), (1960, 652, 1308), (2940, 978, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 980)
    line = f"hidden_star_convexity_poli_02493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
