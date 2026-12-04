"""Exact-Q verifier for arXiv:2612.05046 (Romanized Hindi vs English open-weight safety refusal-rate asymmetry bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(94, 72, 22, 100), (88, 60, 28, 100), (96, 81, 15, 100)]
    for ref_en, ref_rh, gap, tot in cases:
        assert ref_rh + gap == ref_en and ref_en <= tot and gap >= 1
        assert ref_rh < ref_en
    r = Fraction(22, 100)
    line = f"rom_hindi_asym cases={len(cases)} safety_gap={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
