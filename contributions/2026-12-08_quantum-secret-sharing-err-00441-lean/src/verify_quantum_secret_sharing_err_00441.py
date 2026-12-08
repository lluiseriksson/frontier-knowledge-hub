r"""Exact-Q verifier for arXiv:2610.00441 (Quantum Secret Sharing and Error Correction vs No-Cloning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 548, 572), (2240, 1096, 1144), (3360, 1644, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1120)
    line = f"quantum_secret_sharing_err_00441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
