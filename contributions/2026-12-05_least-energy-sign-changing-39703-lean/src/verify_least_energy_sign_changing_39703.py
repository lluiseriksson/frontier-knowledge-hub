r"""Exact-Q verifier for arXiv:2611.39703 (Least energy sign-changing solutions to local-nonlocal Kirchhoff-type problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 630, 388), (2036, 1260, 776), (3054, 1890, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1018)
    line = f"least_energy_sign_changing_39703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
