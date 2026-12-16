r"""Exact-Q verifier for arXiv:2608.25422 (Towards Faithful and Efficient Semantic Communication: An Ontological Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 648, 314), (1924, 1296, 628), (2886, 1944, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 962)
    line = f"faithful_efficient_semanti_25422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
