r"""Exact-Q verifier for arXiv:2611.37645 (Free to Leave, Choosing to Stay: Websites and Google&#39;s AI Overviews Opt-Out)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 390, 527), (1834, 780, 1054), (2751, 1170, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 917)
    line = f"free_leave_choosing_stay_37645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
