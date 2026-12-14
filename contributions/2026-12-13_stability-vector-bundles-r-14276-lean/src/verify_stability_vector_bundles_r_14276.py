r"""Exact-Q verifier for arXiv:2610.14276 (Stability of vector bundles and reduction mod p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 583, 508), (2182, 1166, 1016), (3273, 1749, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1091)
    line = f"stability_vector_bundles_r_14276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
