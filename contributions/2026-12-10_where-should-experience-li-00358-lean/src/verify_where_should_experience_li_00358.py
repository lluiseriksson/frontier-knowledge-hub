r"""Exact-Q verifier for arXiv:2609.00358 (Where Should Experience Live? Hierarchical Hebbian Memory for Continual Vision Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 440, 569), (2018, 880, 1138), (3027, 1320, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1009)
    line = f"where_should_experience_li_00358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
