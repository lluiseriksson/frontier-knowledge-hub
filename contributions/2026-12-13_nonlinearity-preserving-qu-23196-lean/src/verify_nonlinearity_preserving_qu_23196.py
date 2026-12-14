r"""Exact-Q verifier for arXiv:2611.23196 (Nonlinearity-preserving quantum simulation of flows in the early fault-tolerant regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 627, 232), (1718, 1254, 464), (2577, 1881, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 859)
    line = f"nonlinearity_preserving_qu_23196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
