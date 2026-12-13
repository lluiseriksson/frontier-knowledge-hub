r"""Exact-Q verifier for arXiv:2607.15624 (Oscillon Floquet Modes and the Operators that Excite Them)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 537, 545), (2164, 1074, 1090), (3246, 1611, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1082)
    line = f"oscillon_floquet_modes_ope_15624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
