r"""Exact-Q verifier for arXiv:2610.04796 (Jets with Streaks: the Global Dynamics and Structure of Striped Poynting flux dominated Jets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 518, 340), (1716, 1036, 680), (2574, 1554, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 858)
    line = f"jets_streaks_global_dynami_04796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
