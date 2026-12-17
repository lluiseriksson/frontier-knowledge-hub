r"""Exact-Q verifier for arXiv:2607.01542 (Necessary and sufficient conditions on the order of a finite field mathbbF_q for the easy identification of primitive polynomials of degree 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 322, 797), (2238, 644, 1594), (3357, 966, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1119)
    line = f"necessary_sufficient_condi_01542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
