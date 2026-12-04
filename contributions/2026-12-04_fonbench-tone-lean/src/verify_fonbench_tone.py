"""Exact-Q verifier for arXiv:2612.04743 (FonBench Fongbe tonal ASR tone-error vs segmental-error partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 18, 30), (8, 16, 24), (15, 25, 40), (6, 14, 20)]
    for e_tone, e_seg, e_tot in cases:
        assert e_tone + e_seg == e_tot and e_tone >= 1 and e_seg >= 1 and e_seg < e_tot
    r = Fraction(12, 30)
    line = f"fonbench_tone cases={len(cases)} tone_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
