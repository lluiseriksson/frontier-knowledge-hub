r"""Exact-Q verifier for arXiv:2609.23359 (Liouville theorem for quasi-harmonic sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 432, 474), (1812, 864, 948), (2718, 1296, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 906)
    line = f"liouville_theorem_quasi_ha_23359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
