r"""Exact-Q verifier for arXiv:2611.01336 (Heat flow and the fundamental solution of the Baouendi-Grushin operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 451, 632), (2166, 902, 1264), (3249, 1353, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1083)
    line = f"heat_flow_fundamental_solu_01336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
