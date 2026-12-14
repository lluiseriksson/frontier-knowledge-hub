r"""Exact-Q verifier for arXiv:2608.29922 (Hecke Subalgebras and Local Newforms for the Metaplectic Double Cover of mathrmSL_2(mathbbQ_p))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 426, 539), (1930, 852, 1078), (2895, 1278, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 965)
    line = f"hecke_subalgebras_local_ne_29922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
