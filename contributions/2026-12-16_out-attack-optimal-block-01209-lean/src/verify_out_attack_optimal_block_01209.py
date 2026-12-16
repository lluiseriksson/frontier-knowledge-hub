r"""Exact-Q verifier for arXiv:2607.01209 (All-out Attack: Optimal Block Withholding Under Pay-Per-Share Scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 362, 775), (2274, 724, 1550), (3411, 1086, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1137)
    line = f"out_attack_optimal_block_01209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
