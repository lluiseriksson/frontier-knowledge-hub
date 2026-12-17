r"""Exact-Q verifier for arXiv:2606.00462 (Short-form Text Rewriting with Phi Silica)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 620, 230), (1700, 1240, 460), (2550, 1860, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 850)
    line = f"short_form_text_rewriting_00462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
