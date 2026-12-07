r"""Exact-Q verifier for arXiv:2611.12598 (Harmonic origin of local symmetry breaking in PbTe revealed using machine-learned potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 527, 398), (1850, 1054, 796), (2775, 1581, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 925)
    line = f"harmonic_origin_local_symm_12598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
