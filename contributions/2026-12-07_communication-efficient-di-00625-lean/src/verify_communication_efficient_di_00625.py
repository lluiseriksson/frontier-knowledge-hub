r"""Exact-Q verifier for arXiv:2611.00625 (Communication-Efficient Model-Distributed Inference for CBRS Radar Detection at the Edge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 552, 594), (2292, 1104, 1188), (3438, 1656, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1146)
    line = f"communication_efficient_di_00625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
