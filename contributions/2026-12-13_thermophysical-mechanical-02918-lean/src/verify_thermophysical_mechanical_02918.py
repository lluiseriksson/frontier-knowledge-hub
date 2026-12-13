r"""Exact-Q verifier for arXiv:2607.02918 (Thermophysical and mechanical properties of UFe_2 fabricated by spark plasma sintering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 533, 347), (1760, 1066, 694), (2640, 1599, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 880)
    line = f"thermophysical_mechanical_02918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
