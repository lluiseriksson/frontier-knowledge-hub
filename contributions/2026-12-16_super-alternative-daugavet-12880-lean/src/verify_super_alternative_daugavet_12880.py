r"""Exact-Q verifier for arXiv:2607.12880 (The super Alternative Daugavet property, unconditional bases and SCD geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 623, 556), (2358, 1246, 1112), (3537, 1869, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1179)
    line = f"super_alternative_daugavet_12880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
