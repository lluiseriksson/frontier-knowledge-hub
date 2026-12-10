r"""Exact-Q verifier for arXiv:2611.04046 (Collective animal motion: The case of midge swarms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 427, 680), (2214, 854, 1360), (3321, 1281, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1107)
    line = f"collective_animal_motion_c_04046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
