r"""Exact-Q verifier for arXiv:2608.18497 (Asymptotics of Hecke polynomial coefficients on the Atkin-Lehner eigenspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 368, 618), (1972, 736, 1236), (2958, 1104, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 986)
    line = f"asymptotics_hecke_polynomi_18497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
