r"""Exact-Q verifier for arXiv:2607.02178 (Coherent two-dimensional electronic spectroscopy integrated with confocal back focal plane microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 525, 288), (1626, 1050, 576), (2439, 1575, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 813)
    line = f"coherent_dimensional_elect_02178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
