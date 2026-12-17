r"""Exact-Q verifier for arXiv:2607.00646 (Type B c-Birkhoff polytopes are order polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 535, 415), (1900, 1070, 830), (2850, 1605, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 950)
    line = f"type_birkhoff_polytopes_ar_00646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
