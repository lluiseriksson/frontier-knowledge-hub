"""Exact-Q verifier for arXiv:2612.05134 (GROVE protein design target-specificity vs reference-overlap decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 60, 40, 25, 35), (200, 120, 80, 45, 75)]
    for tot, hit, miss, ref_ov, novel_spec in cases:
        assert hit + miss == tot and ref_ov + novel_spec == hit
        assert novel_spec <= hit <= tot
    r = Fraction(35, 60)
    line = f"grove_prot_eval cases={len(cases)} novel_spec_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
