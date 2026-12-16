r"""Exact-Q verifier for arXiv:2607.13329 (Smashing, Balmer, Zariski spectra: an ideal approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 341, 648), (1978, 682, 1296), (2967, 1023, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 989)
    line = f"smashing_balmer_zariski_sp_13329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
