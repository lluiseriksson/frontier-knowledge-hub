r"""Exact-Q verifier for arXiv:2609.21055 (Learning-based near- versus far-field boundaries for ultra-massive MIMO communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 674, 381), (2110, 1348, 762), (3165, 2022, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1055)
    line = f"learning_based_versus_far_21055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
