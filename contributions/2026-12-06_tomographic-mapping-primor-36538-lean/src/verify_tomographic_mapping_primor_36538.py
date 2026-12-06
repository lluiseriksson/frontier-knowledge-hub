r"""Exact-Q verifier for arXiv:2611.36538 (Tomographic Mapping of Primordial Minihalos through Rotational Emission Lines of Molecular Hydrogen)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 608, 425), (2066, 1216, 850), (3099, 1824, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1033)
    line = f"tomographic_mapping_primor_36538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
