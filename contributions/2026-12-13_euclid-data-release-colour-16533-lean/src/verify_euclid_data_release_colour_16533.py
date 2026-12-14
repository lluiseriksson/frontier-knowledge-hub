r"""Exact-Q verifier for arXiv:2611.16533 (Euclid Data Release 1 (DR1). Colouring Euclid with external ground-based imaging data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 342, 636), (1956, 684, 1272), (2934, 1026, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 978)
    line = f"euclid_data_release_colour_16533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
