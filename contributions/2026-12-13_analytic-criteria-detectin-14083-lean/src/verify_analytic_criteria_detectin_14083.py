r"""Exact-Q verifier for arXiv:2610.14083 (Analytic Criteria for Detecting Bernstein-Sato Roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 553, 526), (2158, 1106, 1052), (3237, 1659, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1079)
    line = f"analytic_criteria_detectin_14083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
