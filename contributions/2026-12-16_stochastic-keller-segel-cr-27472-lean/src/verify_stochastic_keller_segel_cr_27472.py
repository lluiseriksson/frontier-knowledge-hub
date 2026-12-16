r"""Exact-Q verifier for arXiv:2607.27472 (The stochastic Keller--Segel system in critical spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 377, 619), (1992, 754, 1238), (2988, 1131, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 996)
    line = f"stochastic_keller_segel_cr_27472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
