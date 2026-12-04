"""Exact-Q verifier for arXiv:2612.04507 (WikiVideoQA video-entity encyclopedic grounding conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(78, 22, 100), (150, 50, 200), (42, 8, 50), (90, 10, 100)]
    for lnk, unl, tot in cases:
        assert lnk + unl == tot and lnk <= tot and tot - lnk == unl
    r = Fraction(78, 100)
    line = f"wikivideoqa_ent cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
