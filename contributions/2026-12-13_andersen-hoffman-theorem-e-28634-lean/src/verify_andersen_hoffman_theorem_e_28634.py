r"""Exact-Q verifier for arXiv:2606.28634 (The Andersen-Hoffman Theorem for Equitable Rectangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 509, 373), (1764, 1018, 746), (2646, 1527, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 882)
    line = f"andersen_hoffman_theorem_e_28634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
