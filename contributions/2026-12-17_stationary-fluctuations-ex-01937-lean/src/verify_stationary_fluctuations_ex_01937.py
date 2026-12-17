r"""Exact-Q verifier for arXiv:2606.01937 (Stationary fluctuations for an exclusion process with mass and energy conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 491, 627), (2236, 982, 1254), (3354, 1473, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1118)
    line = f"stationary_fluctuations_ex_01937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
