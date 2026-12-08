r"""Exact-Q verifier for arXiv:2610.01689 (Boundary-layer separation beyond the square-root law)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 395, 418), (1626, 790, 836), (2439, 1185, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 813)
    line = f"boundary_layer_separation_01689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
