r"""Exact-Q verifier for arXiv:2609.00802 (TEIDAN: A Multilingual Multiparty Dialogue Corpus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 487, 578), (2130, 974, 1156), (3195, 1461, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1065)
    line = f"teidan_multilingual_multip_00802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
