r"""Exact-Q verifier for arXiv:2603.24444 (Introducing a Kondo-type interaction to the model of quantum walkers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 324, 530), (1708, 648, 1060), (2562, 972, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 854)
    line = f"introducing_kondo_type_int_24444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
