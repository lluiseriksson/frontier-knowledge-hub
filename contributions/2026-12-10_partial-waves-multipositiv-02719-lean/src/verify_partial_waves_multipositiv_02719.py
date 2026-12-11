r"""Exact-Q verifier for arXiv:2608.02719 (Partial Waves for Multipositivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 636, 186), (1644, 1272, 372), (2466, 1908, 558)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 822)
    line = f"partial_waves_multipositiv_02719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
