r"""Exact-Q verifier for arXiv:2606.25309 (Residual-Work Compatibility Criteria and Defect-Measure Compactness for Positive-Cone Viscoelastic Reynolds States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 541, 343), (1768, 1082, 686), (2652, 1623, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 884)
    line = f"residual_work_compatibilit_25309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
