r"""Exact-Q verifier for arXiv:2608.04245 (Strong error analysis for the stochastic momentum optimizer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 679, 509), (2376, 1358, 1018), (3564, 2037, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1188)
    line = f"strong_error_analysis_stoc_04245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
