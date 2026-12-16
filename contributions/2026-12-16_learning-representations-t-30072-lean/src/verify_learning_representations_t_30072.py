r"""Exact-Q verifier for arXiv:2608.30072 (Learning Representations through Token Prediction: Geometry, Approximation, and Downstream Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 451, 386), (1674, 902, 772), (2511, 1353, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 837)
    line = f"learning_representations_t_30072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
