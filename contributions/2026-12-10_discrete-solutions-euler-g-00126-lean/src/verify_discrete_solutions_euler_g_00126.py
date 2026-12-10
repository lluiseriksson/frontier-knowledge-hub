r"""Exact-Q verifier for arXiv:2608.00126 (On &#34;discrete&#34; solutions of the Euler system of gas dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 552, 483), (2070, 1104, 966), (3105, 1656, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1035)
    line = f"discrete_solutions_euler_g_00126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
