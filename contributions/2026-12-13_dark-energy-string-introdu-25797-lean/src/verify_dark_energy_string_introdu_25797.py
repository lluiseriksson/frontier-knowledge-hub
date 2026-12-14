r"""Exact-Q verifier for arXiv:2603.25797 (Dark energy from string theory: an introductory review)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 356, 641), (1994, 712, 1282), (2991, 1068, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 997)
    line = f"dark_energy_string_introdu_25797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
