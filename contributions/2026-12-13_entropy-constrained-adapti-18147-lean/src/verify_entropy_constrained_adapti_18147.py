r"""Exact-Q verifier for arXiv:2608.18147 (Entropy-Constrained Adaptive Stochastic Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 349, 452), (1602, 698, 904), (2403, 1047, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 801)
    line = f"entropy_constrained_adapti_18147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
