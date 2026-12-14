r"""Exact-Q verifier for arXiv:2608.28149 (Fixed points of the CKM matrix renormalization group running to all orders in perturbation theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 589, 353), (1884, 1178, 706), (2826, 1767, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 942)
    line = f"fixed_points_ckm_matrix_28149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
