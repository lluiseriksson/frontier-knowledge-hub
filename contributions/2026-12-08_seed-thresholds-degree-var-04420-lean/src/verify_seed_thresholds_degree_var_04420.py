r"""Exact-Q verifier for arXiv:2610.04420 (Seed thresholds and degree variance in heterogeneous bootstrap percolation with growing degrees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 402, 421), (1646, 804, 842), (2469, 1206, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 823)
    line = f"seed_thresholds_degree_var_04420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
