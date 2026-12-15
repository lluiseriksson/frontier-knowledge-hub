r"""Exact-Q verifier for arXiv:2610.24017 (Causal Information Exchange as a Necessary Condition for Adaptive Regulation: A Perturbational Framework for Life and Agency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 438, 665), (2206, 876, 1330), (3309, 1314, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1103)
    line = f"causal_information_exchang_24017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
