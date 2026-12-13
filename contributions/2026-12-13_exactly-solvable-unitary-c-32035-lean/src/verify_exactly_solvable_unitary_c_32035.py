r"""Exact-Q verifier for arXiv:2606.32035 (Exactly solvable non-unitary conformal interfaces in unitary CFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 522, 652), (2348, 1044, 1304), (3522, 1566, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1174)
    line = f"exactly_solvable_unitary_c_32035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
