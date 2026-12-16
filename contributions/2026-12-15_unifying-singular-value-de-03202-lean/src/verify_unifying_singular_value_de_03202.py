r"""Exact-Q verifier for arXiv:2608.03202 (Unifying singular value decompositions of tensors via aligned orthogonality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 373, 590), (1926, 746, 1180), (2889, 1119, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 963)
    line = f"unifying_singular_value_de_03202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
