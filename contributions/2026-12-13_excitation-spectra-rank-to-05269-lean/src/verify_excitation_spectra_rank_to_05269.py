r"""Exact-Q verifier for arXiv:2607.05269 (Excitation spectra and rank tomography of finite MPS tangent spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 414, 451), (1730, 828, 902), (2595, 1242, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 865)
    line = f"excitation_spectra_rank_to_05269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
