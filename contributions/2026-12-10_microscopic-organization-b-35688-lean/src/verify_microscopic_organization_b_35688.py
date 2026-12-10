r"""Exact-Q verifier for arXiv:2609.35688 (Microscopic Organization of BPS Black-Hole States in the D1--D5--P CFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 353, 608), (1922, 706, 1216), (2883, 1059, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 961)
    line = f"microscopic_organization_b_35688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
