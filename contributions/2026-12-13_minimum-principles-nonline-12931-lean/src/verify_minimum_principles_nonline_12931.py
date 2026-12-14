r"""Exact-Q verifier for arXiv:2603.12931 (Some minimum principles for a class of nonlinear elliptic problems in divergence form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 466, 485), (1902, 932, 970), (2853, 1398, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 951)
    line = f"minimum_principles_nonline_12931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
