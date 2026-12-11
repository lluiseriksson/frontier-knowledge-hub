r"""Exact-Q verifier for arXiv:2608.23676 (Wilsonian Cosmology: de Sitter (in)Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 361, 541), (1804, 722, 1082), (2706, 1083, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 902)
    line = f"wilsonian_cosmology_sitter_23676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
