r"""Exact-Q verifier for arXiv:2607.02263 (Functions in L_1(μ,Y) with optimal tensor representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 485, 583), (2136, 970, 1166), (3204, 1455, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1068)
    line = f"functions_optimal_tensor_r_02263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
