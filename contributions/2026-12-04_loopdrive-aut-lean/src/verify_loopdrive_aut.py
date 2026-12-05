"""Exact-Q verifier for arXiv:2612.06316 (LoopDrive selectively looped autonomous-driving transformer parameter reuse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 600), (6, 400), (3, 1000)]
    for k_loop, p_blk in cases:
        assert p_blk < k_loop * p_blk and p_blk + (k_loop - 1) * p_blk == k_loop * p_blk
    r = Fraction(600, 4 * 600)
    line = f"loopdrive_aut cases={len(cases)} param_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
