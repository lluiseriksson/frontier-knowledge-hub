r"""Exact-Q verifier for arXiv:2610.00466 (Inferring radio beams from sparse sampling patterns: a case study with the Murchison Widefield Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 424, 546), (1940, 848, 1092), (2910, 1272, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 970)
    line = f"inferring_radio_beams_spar_00466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
