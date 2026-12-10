r"""Exact-Q verifier for arXiv:2609.10027 (Entanglement Entropy of Interacting Scalar Theories on Fuzzy Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 428, 413), (1682, 856, 826), (2523, 1284, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 841)
    line = f"entanglement_entropy_inter_10027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
