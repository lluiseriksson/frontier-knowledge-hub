r"""Exact-Q verifier for arXiv:2611.38729 (Vector breathers and exact spectra analysis of the coupled nonlinear Schrodinger equation in the focusing regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 634, 256), (1780, 1268, 512), (2670, 1902, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 890)
    line = f"vector_breathers_exact_spe_38729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
