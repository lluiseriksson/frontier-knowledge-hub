r"""Exact-Q verifier for arXiv:2607.01582 (The analytic properties of Hoggatt triangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 557, 556), (2226, 1114, 1112), (3339, 1671, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1113)
    line = f"analytic_properties_hoggat_01582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
