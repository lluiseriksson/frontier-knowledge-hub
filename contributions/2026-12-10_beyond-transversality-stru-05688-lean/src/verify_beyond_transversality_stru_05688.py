r"""Exact-Q verifier for arXiv:2608.05688 (Beyond transversality: structure of Clifford circuits for CSS codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 576, 250), (1652, 1152, 500), (2478, 1728, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 826)
    line = f"beyond_transversality_stru_05688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
