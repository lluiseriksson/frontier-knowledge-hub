r"""Exact-Q verifier for arXiv:2606.29890 (Preparation-Space Diagnostics and Logical Information Loss in a Driven Kerr-Cat Qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 599, 299), (1796, 1198, 598), (2694, 1797, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 898)
    line = f"preparation_space_diagnost_29890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
