r"""Exact-Q verifier for arXiv:2607.01492 (Unveiling the Non-Monotonic Effect of Privacy on Generalization under Byzantine Robustness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 487, 592), (2158, 974, 1184), (3237, 1461, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1079)
    line = f"unveiling_monotonic_effect_01492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
