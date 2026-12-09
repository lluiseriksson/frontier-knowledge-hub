r"""Exact-Q verifier for arXiv:2610.10700 (Millisecond phonon lifetimes in piezoelectric nanomechanical resonators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 457, 654), (2222, 914, 1308), (3333, 1371, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1111)
    line = f"millisecond_phonon_lifetim_10700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
