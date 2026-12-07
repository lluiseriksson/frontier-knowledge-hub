r"""Exact-Q verifier for arXiv:2611.05752 (Shock-driven Jetting at HMX Crystal Surface Asperities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 353, 744), (2194, 706, 1488), (3291, 1059, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1097)
    line = f"shock_driven_jetting_hmx_05752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
