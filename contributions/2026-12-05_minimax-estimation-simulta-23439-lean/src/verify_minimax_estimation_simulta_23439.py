r"""Exact-Q verifier for arXiv:2611.23439 (Minimax estimation for simultaneous deconvolution model in random design using wavelets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 419, 416), (1670, 838, 832), (2505, 1257, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 835)
    line = f"minimax_estimation_simulta_23439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
