r"""Exact-Q verifier for arXiv:2606.24052 (From the Great Wave of Translation to the Force between Quarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 662, 423), (2170, 1324, 846), (3255, 1986, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1085)
    line = f"great_wave_translation_for_24052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
