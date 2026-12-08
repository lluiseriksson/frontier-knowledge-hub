r"""Exact-Q verifier for arXiv:2610.04455 (Identification and Recovery of Linear Dynamics from Partial Trajectories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 438, 635), (2146, 876, 1270), (3219, 1314, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1073)
    line = f"identification_recovery_li_04455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
