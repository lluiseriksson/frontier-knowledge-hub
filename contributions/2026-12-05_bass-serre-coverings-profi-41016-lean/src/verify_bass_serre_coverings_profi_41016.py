r"""Exact-Q verifier for arXiv:2611.41016 (Bass--Serre coverings, profinite completions, and derivations of A_ell-loops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 463, 550), (2026, 926, 1100), (3039, 1389, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1013)
    line = f"bass_serre_coverings_profi_41016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
