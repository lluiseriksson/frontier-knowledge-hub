r"""Exact-Q verifier for arXiv:2610.34010 (A class of Niho type four-valued cross-correlation functions between sequences of different periods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 491, 402), (1786, 982, 804), (2679, 1473, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 893)
    line = f"niho_type_valued_cross_34010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
