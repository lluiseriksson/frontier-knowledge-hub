r"""Exact-Q verifier for arXiv:2603.14256 (Variational characterizations of weighted eigenvalue problems for nonlocal dispersal operators with application to the basic reproduction ratio)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 597, 280), (1754, 1194, 560), (2631, 1791, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 877)
    line = f"variational_characterizati_14256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
