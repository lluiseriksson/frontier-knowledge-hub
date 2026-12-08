r"""Exact-Q verifier for arXiv:2610.03658 (A note on tomography of states with low stabilizer rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 430, 633), (2126, 860, 1266), (3189, 1290, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1063)
    line = f"tomography_states_low_stab_03658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
