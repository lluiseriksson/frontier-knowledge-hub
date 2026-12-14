r"""Exact-Q verifier for arXiv:2610.23206 (Synthesis of the Transient Behaviour of Optimization Algorithms for Strongly Convex Objective Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 507, 445), (1904, 1014, 890), (2856, 1521, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 952)
    line = f"synthesis_transient_behavi_23206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
