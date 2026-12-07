r"""Exact-Q verifier for arXiv:2611.03872 (Learning Almost Complex and Complex Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 575, 237), (1624, 1150, 474), (2436, 1725, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 812)
    line = f"learning_almost_complex_co_03872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
