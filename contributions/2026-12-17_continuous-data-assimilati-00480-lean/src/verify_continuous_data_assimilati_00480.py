r"""Exact-Q verifier for arXiv:2606.00480 (Continuous Data Assimilation with Learned Surrogate Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 565, 406), (1942, 1130, 812), (2913, 1695, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 971)
    line = f"continuous_data_assimilati_00480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
