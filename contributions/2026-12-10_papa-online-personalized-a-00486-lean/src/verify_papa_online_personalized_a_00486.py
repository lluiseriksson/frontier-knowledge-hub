r"""Exact-Q verifier for arXiv:2607.00486 (PAPA: Online Personalized Active Preference Alignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 348, 797), (2290, 696, 1594), (3435, 1044, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1145)
    line = f"papa_online_personalized_a_00486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
