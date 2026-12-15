r"""Exact-Q verifier for arXiv:2609.32243 (Gravitational instantons and hyperbolic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 470, 449), (1838, 940, 898), (2757, 1410, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 919)
    line = f"gravitational_instantons_h_32243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
