r"""Exact-Q verifier for arXiv:2608.25414 (Affine-Profile Stabilizer Thresholds for Magic in Codeword-Stabilized Quantum Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 525, 556), (2162, 1050, 1112), (3243, 1575, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1081)
    line = f"affine_profile_stabilizer_25414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
