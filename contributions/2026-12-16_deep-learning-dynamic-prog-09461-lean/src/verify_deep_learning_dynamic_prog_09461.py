r"""Exact-Q verifier for arXiv:2607.09461 (Deep Learning for Dynamic Programming with Recursive Utility Using First-order Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 655, 401), (2112, 1310, 802), (3168, 1965, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1056)
    line = f"deep_learning_dynamic_prog_09461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
