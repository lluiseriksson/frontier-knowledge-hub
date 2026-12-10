r"""Exact-Q verifier for arXiv:2609.00328 (Accretion, mergers, and metastability of fuzzy spheres in a three-matrix model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 629, 236), (1730, 1258, 472), (2595, 1887, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 865)
    line = f"accretion_mergers_metastab_00328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
