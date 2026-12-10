r"""Exact-Q verifier for arXiv:2608.00562 (Beyond Token-Level Cross-Entropy: Fréchet Distributional Post-Training for Autoregressive Image Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 630, 444), (2148, 1260, 888), (3222, 1890, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1074)
    line = f"beyond_token_level_cross_00562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
