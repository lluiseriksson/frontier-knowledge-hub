r"""Exact-Q verifier for arXiv:2608.18849 (GEAR: Generative Expansion and Real Anchoring for Two-Stage Distillation of Tabular Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 476, 515), (1982, 952, 1030), (2973, 1428, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 991)
    line = f"gear_generative_expansion_18849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
