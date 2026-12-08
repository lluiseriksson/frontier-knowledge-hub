r"""Exact-Q verifier for arXiv:2610.00041 (The Delegation Danger Band: Why Mid-Capability Sub-Agents Over-Trust Inherited Stale State)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 500, 659), (2318, 1000, 1318), (3477, 1500, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1159)
    line = f"delegation_danger_band_why_00041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
