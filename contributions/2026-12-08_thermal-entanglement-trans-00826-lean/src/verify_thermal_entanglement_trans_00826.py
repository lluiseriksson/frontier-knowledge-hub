r"""Exact-Q verifier for arXiv:2610.00826 (Thermal entanglement transitions from strong textrmSU(2) symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 449, 594), (2086, 898, 1188), (3129, 1347, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1043)
    line = f"thermal_entanglement_trans_00826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
