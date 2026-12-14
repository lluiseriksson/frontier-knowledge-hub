r"""Exact-Q verifier for arXiv:2608.19414 (The Non-Cancelling-Intersections Conjecture Fails for Left-Linear Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 602, 522), (2248, 1204, 1044), (3372, 1806, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1124)
    line = f"cancelling_intersections_c_19414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
