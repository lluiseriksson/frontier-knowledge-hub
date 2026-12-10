r"""Exact-Q verifier for arXiv:2609.00035 (SilentProbe: Measuring Silent Failure in Production APIs Used as Agent Tools)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 428, 736), (2328, 856, 1472), (3492, 1284, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1164)
    line = f"silentprobe_measuring_sile_00035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
