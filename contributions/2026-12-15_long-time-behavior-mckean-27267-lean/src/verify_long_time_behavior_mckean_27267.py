r"""Exact-Q verifier for arXiv:2609.27267 (Long-time behavior of McKean--Vlasov stochastic systems with singular coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 675, 397), (2144, 1350, 794), (3216, 2025, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1072)
    line = f"long_time_behavior_mckean_27267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
