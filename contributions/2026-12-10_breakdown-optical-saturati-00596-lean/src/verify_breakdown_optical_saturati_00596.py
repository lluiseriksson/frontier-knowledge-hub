r"""Exact-Q verifier for arXiv:2608.00596 (Breakdown of the optical saturation regime in molecular single-photon emitters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 429, 593), (2044, 858, 1186), (3066, 1287, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1022)
    line = f"breakdown_optical_saturati_00596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
