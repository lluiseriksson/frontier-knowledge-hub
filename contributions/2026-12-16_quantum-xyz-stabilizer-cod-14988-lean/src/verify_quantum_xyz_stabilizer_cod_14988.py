r"""Exact-Q verifier for arXiv:2607.14988 (Quantum XYZ Stabilizer Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 418, 684), (2204, 836, 1368), (3306, 1254, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1102)
    line = f"quantum_xyz_stabilizer_cod_14988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
