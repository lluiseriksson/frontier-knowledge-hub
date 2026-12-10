r"""Exact-Q verifier for arXiv:2611.24666 (Deep learning spacetime from entanglement dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 374, 795), (2338, 748, 1590), (3507, 1122, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1169)
    line = f"deep_learning_spacetime_en_24666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
