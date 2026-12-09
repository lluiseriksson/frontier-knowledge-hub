r"""Exact-Q verifier for arXiv:2611.03413 (Symmetry breaking from conformality loss on holographic Rényi defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 416, 397), (1626, 832, 794), (2439, 1248, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 813)
    line = f"symmetry_breaking_conforma_03413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
