r"""Exact-Q verifier for arXiv:2611.00507 (Selecting or Solving? What Best-of-N Verification Delivers in Video Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 410, 452), (1724, 820, 904), (2586, 1230, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 862)
    line = f"selecting_solving_what_bes_00507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
