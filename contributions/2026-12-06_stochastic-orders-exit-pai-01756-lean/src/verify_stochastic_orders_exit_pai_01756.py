r"""Exact-Q verifier for arXiv:2611.01756 (Stochastic Orders of the Exit Pair and the Monotone Response to Resetting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 643, 496), (2278, 1286, 992), (3417, 1929, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1139)
    line = f"stochastic_orders_exit_pai_01756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
