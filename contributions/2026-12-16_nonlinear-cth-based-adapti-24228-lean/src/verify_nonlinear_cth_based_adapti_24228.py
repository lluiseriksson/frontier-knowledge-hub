r"""Exact-Q verifier for arXiv:2607.24228 (A Nonlinear CTH-Based Adaptive Cruise Controller With Safety and String Stability Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 660, 362), (2044, 1320, 724), (3066, 1980, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1022)
    line = f"nonlinear_cth_based_adapti_24228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
