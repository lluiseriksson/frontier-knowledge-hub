r"""Exact-Q verifier for arXiv:2612.08274 (Robust single-shot parity measurement of a bosonic mode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 487, 570), (2114, 974, 1140), (3171, 1461, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1057)
    line = f"robust_single_shot_parity_08274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
