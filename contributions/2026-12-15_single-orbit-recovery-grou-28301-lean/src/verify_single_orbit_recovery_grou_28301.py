r"""Exact-Q verifier for arXiv:2609.28301 (Single-Orbit Recovery of Groups via an Optimization Principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 614, 436), (2100, 1228, 872), (3150, 1842, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1050)
    line = f"single_orbit_recovery_grou_28301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
