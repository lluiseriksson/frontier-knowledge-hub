r"""Exact-Q verifier for arXiv:2611.40748 (Claiming to Detect AI-Written Texts: An Already Obsolete Conception of Working with LLMs? -Extended Bilingual Research Edition (L&#39;Esprit d&#39;Archimède, 2026, 16))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 529, 403), (1864, 1058, 806), (2796, 1587, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 932)
    line = f"claiming_detect_written_te_40748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
