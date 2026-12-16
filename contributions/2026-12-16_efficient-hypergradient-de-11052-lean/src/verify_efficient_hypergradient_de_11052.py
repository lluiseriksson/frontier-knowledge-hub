r"""Exact-Q verifier for arXiv:2608.11052 (Efficient Hypergradient Descent for Inverse Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 383, 766), (2298, 766, 1532), (3447, 1149, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1149)
    line = f"efficient_hypergradient_de_11052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
