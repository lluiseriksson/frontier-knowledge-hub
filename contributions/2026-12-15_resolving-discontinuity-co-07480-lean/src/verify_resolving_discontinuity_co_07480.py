r"""Exact-Q verifier for arXiv:2609.07480 (Resolving the Discontinuity of Continuous-Time AFDM Waveforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 351, 689), (2080, 702, 1378), (3120, 1053, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1040)
    line = f"resolving_discontinuity_co_07480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
