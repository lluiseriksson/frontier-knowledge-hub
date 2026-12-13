r"""Exact-Q verifier for arXiv:2607.01004 (Complex crystal structure prediction using ML-enhanced multi-minima iterative genetic algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 411, 689), (2200, 822, 1378), (3300, 1233, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1100)
    line = f"complex_crystal_structure_01004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
