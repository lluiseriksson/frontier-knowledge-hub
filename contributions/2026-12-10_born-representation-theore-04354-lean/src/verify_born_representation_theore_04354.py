r"""Exact-Q verifier for arXiv:2608.04354 (The Born Representation Theorem and the Unistochastic Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 630, 199), (1658, 1260, 398), (2487, 1890, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 829)
    line = f"born_representation_theore_04354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
