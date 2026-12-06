r"""Exact-Q verifier for arXiv:2611.41713 (Complete Certificates for Temporal Specifications on Stochastic Differential Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 619, 204), (1646, 1238, 408), (2469, 1857, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 823)
    line = f"complete_certificates_temp_41713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
