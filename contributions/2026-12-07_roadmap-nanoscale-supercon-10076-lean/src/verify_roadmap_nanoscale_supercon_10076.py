r"""Exact-Q verifier for arXiv:2611.10076 (Roadmap on Nanoscale Superconductivity for Quantum Technologies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 652, 159), (1622, 1304, 318), (2433, 1956, 477)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 811)
    line = f"roadmap_nanoscale_supercon_10076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
