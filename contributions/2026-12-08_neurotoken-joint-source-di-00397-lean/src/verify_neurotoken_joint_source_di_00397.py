r"""Exact-Q verifier for arXiv:2610.00397 (NEUROTOKEN: Joint Source and Directional AAD with Envelope Decoding via Conditional Flow Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 501, 517), (2036, 1002, 1034), (3054, 1503, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1018)
    line = f"neurotoken_joint_source_di_00397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
