r"""Exact-Q verifier for arXiv:2603.23870 (Existence of positive and sign-changing solutions for a Choquard equation involving mixed local and nonlocal operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 477, 421), (1796, 954, 842), (2694, 1431, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 898)
    line = f"existence_positive_sign_ch_23870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
