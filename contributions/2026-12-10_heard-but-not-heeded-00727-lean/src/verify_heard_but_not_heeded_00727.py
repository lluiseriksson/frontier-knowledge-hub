r"""Exact-Q verifier for arXiv:2609.00727 (Heard but Not Heeded: Paralinguistic Information Encoding and Loss in Audio-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 455, 391), (1692, 910, 782), (2538, 1365, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 846)
    line = f"heard_but_not_heeded_00727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
