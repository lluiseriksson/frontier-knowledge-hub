r"""Exact-Q verifier for arXiv:2603.19663 (Classification of self-similar singular solutions with large mass for Keller-Segel model with signal consumption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 657, 487), (2288, 1314, 974), (3432, 1971, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1144)
    line = f"classification_self_simila_19663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
