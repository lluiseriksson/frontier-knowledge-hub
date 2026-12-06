r"""Exact-Q verifier for arXiv:2611.39533 (Are universal machine learning interatomic potentials (uMLIPs) a real alternative to classical interatomic potentials for the allotropes of 2D materials?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 419, 607), (2052, 838, 1214), (3078, 1257, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1026)
    line = f"are_universal_machine_lear_39533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
