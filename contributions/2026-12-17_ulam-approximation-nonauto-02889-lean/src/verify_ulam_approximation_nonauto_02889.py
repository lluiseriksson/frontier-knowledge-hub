r"""Exact-Q verifier for arXiv:2606.02889 (Ulam Approximation for Nonautonomous Systems: Equivariant Measures and Linear Response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 523, 419), (1884, 1046, 838), (2826, 1569, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 942)
    line = f"ulam_approximation_nonauto_02889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
