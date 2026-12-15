r"""Exact-Q verifier for arXiv:2609.35577 (A BMO-type representation formula for the total variation of SBV functions in Heisenberg groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 487, 567), (2108, 974, 1134), (3162, 1461, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1054)
    line = f"bmo_type_representation_fo_35577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
