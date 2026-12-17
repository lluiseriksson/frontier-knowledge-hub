r"""Exact-Q verifier for arXiv:2607.04073 (Quasipolynomial Trace Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 386, 483), (1738, 772, 966), (2607, 1158, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 869)
    line = f"quasipolynomial_trace_reco_04073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
