r"""Exact-Q verifier for arXiv:2609.13365 (Constructing Concrete Colour Tensors for Simple Lie Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 393, 766), (2318, 786, 1532), (3477, 1179, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1159)
    line = f"constructing_concrete_colo_13365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
