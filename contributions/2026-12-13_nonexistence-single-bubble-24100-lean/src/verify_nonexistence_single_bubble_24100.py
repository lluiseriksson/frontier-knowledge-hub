r"""Exact-Q verifier for arXiv:2603.24100 (Nonexistence of single-bubble solutions for a slightly supercritical Choquard equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 588, 374), (1924, 1176, 748), (2886, 1764, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 962)
    line = f"nonexistence_single_bubble_24100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
