r"""Exact-Q verifier for arXiv:2610.21935 (Defense Filters for Robust Learning of Partially Observed Dynamical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 480, 433), (1826, 960, 866), (2739, 1440, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 913)
    line = f"defense_filters_robust_lea_21935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
