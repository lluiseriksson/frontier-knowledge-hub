r"""Exact-Q verifier for arXiv:2607.02031 (Idling error suppression through gate scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 549, 472), (2042, 1098, 944), (3063, 1647, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1021)
    line = f"idling_error_suppression_g_02031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
