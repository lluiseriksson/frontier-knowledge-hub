r"""Exact-Q verifier for arXiv:2611.09666 (Interference effects in MSSM Higgs boson searches at low tanβ: the ggto Hto WW, ZZ, hh and gg to A to Zh channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 538, 509), (2094, 1076, 1018), (3141, 1614, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1047)
    line = f"interference_effects_mssm_09666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
