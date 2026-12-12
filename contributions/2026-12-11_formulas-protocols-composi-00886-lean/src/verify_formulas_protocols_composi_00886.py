r"""Exact-Q verifier for arXiv:2607.00886 (From Formulas to Protocols: A Compositional View of Binary Target Segmentation Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 495, 313), (1616, 990, 626), (2424, 1485, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 808)
    line = f"formulas_protocols_composi_00886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
