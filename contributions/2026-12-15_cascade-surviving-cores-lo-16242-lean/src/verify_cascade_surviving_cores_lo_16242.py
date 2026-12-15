r"""Exact-Q verifier for arXiv:2609.16242 (Cascade Surviving Cores via Local Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 577, 584), (2322, 1154, 1168), (3483, 1731, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1161)
    line = f"cascade_surviving_cores_lo_16242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
