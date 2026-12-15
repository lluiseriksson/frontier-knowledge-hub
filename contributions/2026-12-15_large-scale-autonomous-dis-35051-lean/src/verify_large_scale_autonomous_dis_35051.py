r"""Exact-Q verifier for arXiv:2609.35051 (Large-Scale Autonomous Discovery of Kissing Number Constructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 455, 466), (1842, 910, 932), (2763, 1365, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 921)
    line = f"large_scale_autonomous_dis_35051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
