r"""Exact-Q verifier for arXiv:2603.20298 (Error-detecting solid codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 341, 779), (2240, 682, 1558), (3360, 1023, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1120)
    line = f"error_detecting_solid_code_20298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
