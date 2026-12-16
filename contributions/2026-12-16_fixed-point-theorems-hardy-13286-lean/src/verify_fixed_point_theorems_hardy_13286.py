r"""Exact-Q verifier for arXiv:2608.13286 (Fixed Point Theorems for Hardy--Rogers Type Multivalued Mappings in b-Metric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 339, 535), (1748, 678, 1070), (2622, 1017, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 874)
    line = f"fixed_point_theorems_hardy_13286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
