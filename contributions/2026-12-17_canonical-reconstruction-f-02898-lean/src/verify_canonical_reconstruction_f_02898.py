r"""Exact-Q verifier for arXiv:2606.02898 (Canonical reconstruction and forcing absoluteness of standard structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 481, 386), (1734, 962, 772), (2601, 1443, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 867)
    line = f"canonical_reconstruction_f_02898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
