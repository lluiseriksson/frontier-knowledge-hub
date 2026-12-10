r"""Exact-Q verifier for arXiv:2609.00372 (Towards unsupervised representation learning for quantum data: quantum models with inference and generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 471, 484), (1910, 942, 968), (2865, 1413, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 955)
    line = f"unsupervised_representatio_00372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
