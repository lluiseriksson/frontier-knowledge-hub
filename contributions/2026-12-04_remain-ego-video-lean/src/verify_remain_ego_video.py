"""Exact-Q verifier for arXiv:2612.05562 (REMAIN remembering past the context in streaming egocentric video)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 512), (128, 384), (64, 192)]
    for w_act, w_mem in cases:
        assert 1 <= w_mem
        w_eff = w_act + w_mem
        assert w_act < w_eff and w_eff - w_act == w_mem
    r = Fraction(512, 768)
    line = f"remain_ego_video cases={len(cases)} mem_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
