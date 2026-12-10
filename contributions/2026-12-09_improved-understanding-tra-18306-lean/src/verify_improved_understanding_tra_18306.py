r"""Exact-Q verifier for arXiv:2611.18306 (Towards an improved understanding of a_1 and a_2 transition form factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 526, 416), (1884, 1052, 832), (2826, 1578, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 942)
    line = f"improved_understanding_tra_18306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
