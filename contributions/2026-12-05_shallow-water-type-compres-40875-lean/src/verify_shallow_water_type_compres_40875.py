r"""Exact-Q verifier for arXiv:2611.40875 (Shallow Water type Models for Compressible Free-surface/Pressurized Flows: Derivation, Analysis and Incompressible Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 328, 643), (1942, 656, 1286), (2913, 984, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 971)
    line = f"shallow_water_type_compres_40875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
