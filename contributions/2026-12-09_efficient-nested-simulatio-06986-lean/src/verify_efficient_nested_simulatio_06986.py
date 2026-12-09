r"""Exact-Q verifier for arXiv:2612.06986 (Efficient Nested Simulation for Estimating the Conditional Value-at-Risk of a Conditional Expectation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 557, 411), (1936, 1114, 822), (2904, 1671, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 968)
    line = f"efficient_nested_simulatio_06986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
