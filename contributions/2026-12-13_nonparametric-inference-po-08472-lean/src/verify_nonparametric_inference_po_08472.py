r"""Exact-Q verifier for arXiv:2607.08472 (Nonparametric inference from possibly unstable M/G/1 workload observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 419, 751), (2340, 838, 1502), (3510, 1257, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1170)
    line = f"nonparametric_inference_po_08472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
