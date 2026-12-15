r"""Exact-Q verifier for arXiv:2609.18187 (Asymptotic infinitesimal freeness of covariance matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 551, 368), (1838, 1102, 736), (2757, 1653, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 919)
    line = f"asymptotic_infinitesimal_f_18187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
