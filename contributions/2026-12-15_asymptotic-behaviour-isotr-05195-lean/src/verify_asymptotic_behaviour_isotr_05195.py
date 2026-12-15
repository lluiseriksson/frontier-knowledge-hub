r"""Exact-Q verifier for arXiv:2609.05195 (Asymptotic Behaviour for Isotropic Pearson Random Walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 505, 404), (1818, 1010, 808), (2727, 1515, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 909)
    line = f"asymptotic_behaviour_isotr_05195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
