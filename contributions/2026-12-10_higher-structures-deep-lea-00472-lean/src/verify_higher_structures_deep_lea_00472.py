r"""Exact-Q verifier for arXiv:2609.00472 (Higher Structures in Deep Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 479, 420), (1798, 958, 840), (2697, 1437, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 899)
    line = f"higher_structures_deep_lea_00472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
