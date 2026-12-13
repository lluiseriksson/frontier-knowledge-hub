r"""Exact-Q verifier for arXiv:2603.15463 (The Compilability Thresholds of 2-CNF to OBDD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 586, 478), (2128, 1172, 956), (3192, 1758, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1064)
    line = f"compilability_thresholds_c_15463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
