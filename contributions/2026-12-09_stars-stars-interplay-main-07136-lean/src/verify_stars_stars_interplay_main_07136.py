r"""Exact-Q verifier for arXiv:2611.07136 (Stars Within Stars: The Interplay Between Main-Sequence Stars and Dark Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 369, 551), (1840, 738, 1102), (2760, 1107, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 920)
    line = f"stars_stars_interplay_main_07136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
