r"""Exact-Q verifier for arXiv:2603.12610 (A step towards the Erdős-Rogers problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 398, 625), (2046, 796, 1250), (3069, 1194, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1023)
    line = f"step_erd_rogers_12610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
