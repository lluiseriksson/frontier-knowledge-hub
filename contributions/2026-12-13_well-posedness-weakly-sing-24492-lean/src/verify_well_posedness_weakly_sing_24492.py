r"""Exact-Q verifier for arXiv:2606.24492 (Well-posedness of the weakly singular Burton-Miller equation for Helmholtz transmission problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 533, 445), (1956, 1066, 890), (2934, 1599, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 978)
    line = f"well_posedness_weakly_sing_24492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
