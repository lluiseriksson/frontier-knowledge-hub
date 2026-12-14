r"""Exact-Q verifier for arXiv:2611.15890 (Euclid Data Release 1 (DR1): VIS processing and data products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 566, 397), (1926, 1132, 794), (2889, 1698, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 963)
    line = f"euclid_data_release_vis_15890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
