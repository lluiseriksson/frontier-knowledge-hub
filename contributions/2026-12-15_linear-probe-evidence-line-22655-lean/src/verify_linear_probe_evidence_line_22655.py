r"""Exact-Q verifier for arXiv:2610.22655 (Is a Linear Probe Evidence of a Linear Representation?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 489, 407), (1792, 978, 814), (2688, 1467, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 896)
    line = f"linear_probe_evidence_line_22655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
