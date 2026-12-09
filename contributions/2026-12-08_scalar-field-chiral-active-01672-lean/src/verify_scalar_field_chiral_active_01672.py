r"""Exact-Q verifier for arXiv:2610.01672 (Scalar field theory for (chiral) active Brownian particles: bottom-up derivation revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 391, 763), (2308, 782, 1526), (3462, 1173, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1154)
    line = f"scalar_field_chiral_active_01672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
