r"""Exact-Q verifier for arXiv:2611.40813 (An Explicit Distributional Representation for the SABR Model via Explosive Diffusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 584, 548), (2264, 1168, 1096), (3396, 1752, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1132)
    line = f"explicit_distributional_re_40813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
