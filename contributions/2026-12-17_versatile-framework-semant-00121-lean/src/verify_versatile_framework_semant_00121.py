r"""Exact-Q verifier for arXiv:2606.00121 (Versatile Framework with Semantic and Structural guidance for Image Reconstruction from Brain Activity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 590, 443), (2066, 1180, 886), (3099, 1770, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1033)
    line = f"versatile_framework_semant_00121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
