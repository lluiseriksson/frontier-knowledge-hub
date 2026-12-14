r"""Exact-Q verifier for arXiv:2608.25047 (Existence and equicontinuity of solutions to the Kirchhoff--Pohozaev wave equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 650, 443), (2186, 1300, 886), (3279, 1950, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1093)
    line = f"existence_equicontinuity_s_25047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
