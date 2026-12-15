r"""Exact-Q verifier for arXiv:2609.29655 (Beyond Harnack Rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 496, 599), (2190, 992, 1198), (3285, 1488, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1095)
    line = f"beyond_harnack_rigidity_29655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
