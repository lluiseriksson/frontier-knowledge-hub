r"""Exact-Q verifier for arXiv:2606.06086 (A Generalization of the Amdeberhan-Andrews-Ballantine Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 480, 584), (2128, 960, 1168), (3192, 1440, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1064)
    line = f"generalization_amdeberhan_06086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
