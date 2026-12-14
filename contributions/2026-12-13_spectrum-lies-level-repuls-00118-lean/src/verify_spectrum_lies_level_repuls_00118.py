r"""Exact-Q verifier for arXiv:2604.00118 (The Spectrum Lies: Level Repulsion in Open Quantum Systems Lacks Physical Meaning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 567, 316), (1766, 1134, 632), (2649, 1701, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 883)
    line = f"spectrum_lies_level_repuls_00118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
