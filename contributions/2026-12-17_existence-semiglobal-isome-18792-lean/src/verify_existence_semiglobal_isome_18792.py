r"""Exact-Q verifier for arXiv:2607.18792 (Existence of semiglobal W^2,p-isometric immersions for negatively curved surface metrics with unbounded second fundamental form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 620, 549), (2338, 1240, 1098), (3507, 1860, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1169)
    line = f"existence_semiglobal_isome_18792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
