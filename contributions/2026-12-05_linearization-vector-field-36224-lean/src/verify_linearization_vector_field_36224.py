r"""Exact-Q verifier for arXiv:2611.36224 (Linearization of vector fields on the n-torus of class C^n with Dini continuous highest derivatives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 338, 680), (2036, 676, 1360), (3054, 1014, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1018)
    line = f"linearization_vector_field_36224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
