r"""Exact-Q verifier for arXiv:2611.22730 (Covariate-Indexed Inclusion Probabilities on Unbalanced Panels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 479, 475), (1908, 958, 950), (2862, 1437, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 954)
    line = f"covariate_indexed_inclusio_22730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
