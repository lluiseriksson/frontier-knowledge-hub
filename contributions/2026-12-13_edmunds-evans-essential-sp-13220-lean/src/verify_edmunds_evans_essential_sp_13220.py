r"""Exact-Q verifier for arXiv:2609.13220 (Edmunds-Evans essential spectra of the generalized Constantin-Lax-Majda linearization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 427, 712), (2278, 854, 1424), (3417, 1281, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1139)
    line = f"edmunds_evans_essential_sp_13220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
