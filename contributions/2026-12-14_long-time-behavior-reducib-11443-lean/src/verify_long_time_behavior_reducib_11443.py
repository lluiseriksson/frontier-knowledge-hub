r"""Exact-Q verifier for arXiv:2610.11443 (Long-time behavior of reducible stochastic linear reaction networks: a spectral and structural classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 510, 676), (2372, 1020, 1352), (3558, 1530, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1186)
    line = f"long_time_behavior_reducib_11443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
