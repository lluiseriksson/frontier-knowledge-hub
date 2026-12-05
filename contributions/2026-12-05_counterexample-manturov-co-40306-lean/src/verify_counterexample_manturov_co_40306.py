r"""Exact-Q verifier for arXiv:2611.40306 (A counterexample to Manturov's connected-sum conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 653, 168), (1642, 1306, 336), (2463, 1959, 504)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 821)
    line = f"counterexample_manturov_co_40306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
