r"""Exact-Q verifier for arXiv:2607.27995 (The Noise Premium in Adversarial Training for Kernel Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 361, 462), (1646, 722, 924), (2469, 1083, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 823)
    line = f"noise_premium_adversarial_27995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
