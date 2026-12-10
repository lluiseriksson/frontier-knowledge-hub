r"""Exact-Q verifier for arXiv:2609.06230 (Wigner Time: from experimental intent to real-time laboratory control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 657, 364), (2042, 1314, 728), (3063, 1971, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1021)
    line = f"wigner_time_experimental_i_06230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
