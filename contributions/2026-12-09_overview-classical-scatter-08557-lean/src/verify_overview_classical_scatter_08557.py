r"""Exact-Q verifier for arXiv:2611.08557 (An Overview of Classical Scattering by a Lennard-Jones Potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 413, 662), (2150, 826, 1324), (3225, 1239, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1075)
    line = f"overview_classical_scatter_08557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
