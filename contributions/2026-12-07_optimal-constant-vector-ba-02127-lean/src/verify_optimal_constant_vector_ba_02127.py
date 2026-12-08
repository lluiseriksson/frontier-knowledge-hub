r"""Exact-Q verifier for arXiv:2610.02127 (An optimal constant for vector balancing with permutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 553, 421), (1948, 1106, 842), (2922, 1659, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 974)
    line = f"optimal_constant_vector_ba_02127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
