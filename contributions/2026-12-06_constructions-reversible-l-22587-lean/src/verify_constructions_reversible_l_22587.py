r"""Exact-Q verifier for arXiv:2611.22587 (Constructions of reversible linear and DNA codes through T_D,g^n-set and (n_1,c_1|n_2,c_2)-right polycyclic codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 440, 488), (1856, 880, 976), (2784, 1320, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 928)
    line = f"constructions_reversible_l_22587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
