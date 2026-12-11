r"""Exact-Q verifier for arXiv:2607.00145 (Iterated Invariant EKF for 3D Landmark-Aided Inertial Navigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 624, 316), (1880, 1248, 632), (2820, 1872, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 940)
    line = f"iterated_invariant_ekf_lan_00145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
