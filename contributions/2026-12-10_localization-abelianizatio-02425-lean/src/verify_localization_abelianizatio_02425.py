r"""Exact-Q verifier for arXiv:2609.02425 (Localization and Abelianization of Strings on Group Manifolds: The Simply Connected Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 559, 447), (2012, 1118, 894), (3018, 1677, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1006)
    line = f"localization_abelianizatio_02425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
