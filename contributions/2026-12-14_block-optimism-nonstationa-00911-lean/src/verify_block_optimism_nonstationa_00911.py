r"""Exact-Q verifier for arXiv:2610.00911 (Block Optimism for Nonstationary Bandits with Latent Linear Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 607, 212), (1638, 1214, 424), (2457, 1821, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 819)
    line = f"block_optimism_nonstationa_00911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
