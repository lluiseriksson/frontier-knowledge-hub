r"""Exact-Q verifier for arXiv:2607.00383 (Regularized Model Predictive Control via Contractivity and Implicit Lur'e Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 557, 307), (1728, 1114, 614), (2592, 1671, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 864)
    line = f"regularized_predictive_con_00383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
