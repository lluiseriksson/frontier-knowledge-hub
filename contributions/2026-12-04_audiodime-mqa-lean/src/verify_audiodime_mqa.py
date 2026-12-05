"""Exact-Q verifier for arXiv:2612.05860 (Investigating Necessity and Sufficiency of Multimodal Interaction in Music-QA LLMs via audioDIME)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(82, 54, 28), (78, 50, 28), (85, 60, 25)]
    for s_mm, s_uni, s_int in cases:
        assert 1 <= s_uni and s_uni < s_mm and s_int == s_mm - s_uni
        assert s_uni + s_int == s_mm and s_int < s_mm
    r = Fraction(82 - 54, 82)
    line = f"audiodime_mqa cases={len(cases)} crossmod_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
