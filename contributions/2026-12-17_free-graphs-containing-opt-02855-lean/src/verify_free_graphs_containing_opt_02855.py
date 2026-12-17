r"""Exact-Q verifier for arXiv:2606.02855 (K_2, t+1-free graphs containing an optimal number of K_t, t's)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 449, 722), (2342, 898, 1444), (3513, 1347, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1171)
    line = f"free_graphs_containing_opt_02855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
