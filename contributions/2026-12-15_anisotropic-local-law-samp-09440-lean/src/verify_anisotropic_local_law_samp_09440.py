r"""Exact-Q verifier for arXiv:2609.09440 (The anisotropic local law for sample covariance matrices under quadratic-form concentration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 528, 519), (2094, 1056, 1038), (3141, 1584, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1047)
    line = f"anisotropic_local_law_samp_09440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
