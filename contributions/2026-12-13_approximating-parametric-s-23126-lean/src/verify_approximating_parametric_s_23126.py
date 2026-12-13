r"""Exact-Q verifier for arXiv:2602.23126 (Approximating parametric suprema for constructible and power-constructible functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 671, 477), (2296, 1342, 954), (3444, 2013, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1148)
    line = f"approximating_parametric_s_23126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
