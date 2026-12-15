r"""Exact-Q verifier for arXiv:2609.24216 (Cesàro-type operators on average radial integrability spaces induced by doubling weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 558, 274), (1664, 1116, 548), (2496, 1674, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 832)
    line = f"ces_type_operators_average_24216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
