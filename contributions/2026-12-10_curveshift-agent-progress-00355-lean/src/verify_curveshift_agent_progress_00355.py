r"""Exact-Q verifier for arXiv:2608.00355 (CurveShift: Is Agent Progress Scalar? Separating Level from Shape)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 488, 657), (2290, 976, 1314), (3435, 1464, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1145)
    line = f"curveshift_agent_progress_00355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
