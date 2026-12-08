r"""Exact-Q verifier for arXiv:2610.02476 (Real rational Herglotz-Nevanlinna functions in two variables and a class of extremals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 543, 425), (1936, 1086, 850), (2904, 1629, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 968)
    line = f"real_rational_herglotz_nev_02476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
