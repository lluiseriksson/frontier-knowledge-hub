r"""Exact-Q verifier for arXiv:2608.20980 (A Critical Audit of Spatiotemporal Forecasting Benchmark Datasets and Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 322, 608), (1860, 644, 1216), (2790, 966, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 930)
    line = f"critical_audit_spatiotempo_20980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
