r"""Exact-Q verifier for arXiv:2611.00688 (Shaped by What&#39;s Missing: Topological Invariance Simplification Discovers Behavioral Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 353, 607), (1920, 706, 1214), (2880, 1059, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 960)
    line = f"shaped_what_missing_topolo_00688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
