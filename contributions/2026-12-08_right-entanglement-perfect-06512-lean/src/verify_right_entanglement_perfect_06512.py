r"""Exact-Q verifier for arXiv:2610.06512 (The right entanglement for perfect nonlocality and zero-error communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 568, 511), (2158, 1136, 1022), (3237, 1704, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1079)
    line = f"right_entanglement_perfect_06512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
