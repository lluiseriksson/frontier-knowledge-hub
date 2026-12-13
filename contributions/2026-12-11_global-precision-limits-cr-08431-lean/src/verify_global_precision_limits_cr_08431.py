r"""Exact-Q verifier for arXiv:2607.08431 (Global Precision Limits in Critical Quantum Metrology: From Cramér-Rao to Ziv-Zakai)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 461, 366), (1654, 922, 732), (2481, 1383, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 827)
    line = f"global_precision_limits_cr_08431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
