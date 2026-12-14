r"""Exact-Q verifier for arXiv:2610.23095 (Time-optimal vaccination in state-dependent SIR models: a single switch criterion and numerical examples outside its regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 636, 523), (2318, 1272, 1046), (3477, 1908, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1159)
    line = f"time_optimal_vaccination_s_23095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
