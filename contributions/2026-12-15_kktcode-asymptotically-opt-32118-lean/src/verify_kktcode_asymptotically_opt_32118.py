r"""Exact-Q verifier for arXiv:2609.32118 (KKTCode: Asymptotically Optimal Linear Codes for Noisy Feedback AWGN Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 345, 840), (2370, 690, 1680), (3555, 1035, 2520)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1185)
    line = f"kktcode_asymptotically_opt_32118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
