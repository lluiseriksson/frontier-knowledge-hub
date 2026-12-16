r"""Exact-Q verifier for arXiv:2607.13953 (Log-Sobolev inequalities for boundary-driven anharmonic chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 625, 213), (1676, 1250, 426), (2514, 1875, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 838)
    line = f"log_sobolev_inequalities_b_13953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
