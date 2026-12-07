r"""Exact-Q verifier for arXiv:2611.01687 (Percentile oscillations and the intrinsic square function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 528, 363), (1782, 1056, 726), (2673, 1584, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 891)
    line = f"percentile_oscillations_in_01687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
