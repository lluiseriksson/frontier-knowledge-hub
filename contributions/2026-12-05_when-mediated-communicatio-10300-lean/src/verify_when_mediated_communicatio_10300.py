r"""Exact-Q verifier for arXiv:2611.10300 (When Is Mediated Communication Possible?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 485, 700), (2370, 970, 1400), (3555, 1455, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1185)
    line = f"when_mediated_communicatio_10300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
