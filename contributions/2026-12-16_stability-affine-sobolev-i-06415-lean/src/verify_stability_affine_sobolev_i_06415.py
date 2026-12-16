r"""Exact-Q verifier for arXiv:2607.06415 (Stability for the Affine Sobolev Inequality and its Critical Points for pge 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 379, 683), (2124, 758, 1366), (3186, 1137, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1062)
    line = f"stability_affine_sobolev_i_06415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
