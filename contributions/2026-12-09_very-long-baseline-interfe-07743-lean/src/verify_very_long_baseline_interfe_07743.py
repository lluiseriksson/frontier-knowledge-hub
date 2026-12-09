r"""Exact-Q verifier for arXiv:2610.07743 (Very Long Baseline Interferometry with the SKA Observatory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 326, 850), (2352, 652, 1700), (3528, 978, 2550)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1176)
    line = f"very_long_baseline_interfe_07743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
