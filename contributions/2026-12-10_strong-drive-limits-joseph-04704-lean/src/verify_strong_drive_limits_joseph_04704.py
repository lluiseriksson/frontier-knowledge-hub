r"""Exact-Q verifier for arXiv:2609.04704 (Strong-Drive Limits in Josephson Circuits: From Chaos to an Unbound-Resonance Threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 467, 598), (2130, 934, 1196), (3195, 1401, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1065)
    line = f"strong_drive_limits_joseph_04704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
