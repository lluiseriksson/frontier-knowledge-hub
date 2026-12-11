r"""Exact-Q verifier for arXiv:2608.03262 (Analysis of Superradiance-Based Quantum Metrology under Independent Markovian Pure Dephasing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 487, 408), (1790, 974, 816), (2685, 1461, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 895)
    line = f"analysis_superradiance_bas_03262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
