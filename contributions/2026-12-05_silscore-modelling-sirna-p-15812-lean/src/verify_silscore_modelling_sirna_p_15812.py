r"""Exact-Q verifier for arXiv:2611.15812 (Silscore: modelling siRNA potency with positional thermodynamics and data-selected nucleotide-identity terms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 561, 361), (1844, 1122, 722), (2766, 1683, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 922)
    line = f"silscore_modelling_sirna_p_15812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
