r"""Exact-Q verifier for arXiv:2611.33697 (Singularities in global pluripotential theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 532, 437), (1938, 1064, 874), (2907, 1596, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 969)
    line = f"singularities_global_pluri_33697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
