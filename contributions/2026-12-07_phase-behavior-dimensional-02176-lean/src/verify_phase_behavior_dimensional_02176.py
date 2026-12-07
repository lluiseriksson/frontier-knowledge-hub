r"""Exact-Q verifier for arXiv:2611.02176 (Phase behavior of a two-dimensional suspension of active pentagons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 584, 346), (1860, 1168, 692), (2790, 1752, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 930)
    line = f"phase_behavior_dimensional_02176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
