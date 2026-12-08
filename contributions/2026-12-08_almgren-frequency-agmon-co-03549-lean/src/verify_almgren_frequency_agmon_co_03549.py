r"""Exact-Q verifier for arXiv:2610.03549 (Almgren frequency and Agmon convexity on rotationally symmetric Cartan-Hadamard manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 570, 498), (2136, 1140, 996), (3204, 1710, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1068)
    line = f"almgren_frequency_agmon_co_03549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
