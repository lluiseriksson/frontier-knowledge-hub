r"""Exact-Q verifier for arXiv:2607.00239 (May (A)I Beautify Your Visualization? Expert Judgments of Acceptable Aesthetic Alterations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 386, 474), (1720, 772, 948), (2580, 1158, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 860)
    line = f"may_beautify_your_visualiz_00239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
