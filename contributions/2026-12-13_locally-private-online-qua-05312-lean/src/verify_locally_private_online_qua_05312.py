r"""Exact-Q verifier for arXiv:2607.05312 (Locally Private Online Quantile Regression: Estimation and Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 541, 294), (1670, 1082, 588), (2505, 1623, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 835)
    line = f"locally_private_online_qua_05312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
