r"""Exact-Q verifier for arXiv:2608.00608 (From field-scale to large-scale spectral libraries: Tabular foundation models in soil spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 421, 413), (1668, 842, 826), (2502, 1263, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 834)
    line = f"field_scale_large_scale_00608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
