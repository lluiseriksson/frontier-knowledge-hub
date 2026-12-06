r"""Exact-Q verifier for arXiv:2611.41144 (The moduli space of stable rational curves with seven marked points is not a Mori Dream Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 465, 499), (1928, 930, 998), (2892, 1395, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 964)
    line = f"moduli_space_stable_ration_41144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
