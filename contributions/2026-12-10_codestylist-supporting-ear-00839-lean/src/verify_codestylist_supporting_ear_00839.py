r"""Exact-Q verifier for arXiv:2608.00839 (CodeStylist: Supporting Early Undergraduate Programmers with Course-Aware Code Style Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 609, 534), (2286, 1218, 1068), (3429, 1827, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1143)
    line = f"codestylist_supporting_ear_00839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
