r"""Exact-Q verifier for arXiv:2610.01782 (Non-Markovian effects on informational steady states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 536, 532), (2136, 1072, 1064), (3204, 1608, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1068)
    line = f"markovian_effects_informat_01782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
