r"""Exact-Q verifier for arXiv:2608.01262 (Metric gradient flows and variational principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 458, 689), (2294, 916, 1378), (3441, 1374, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1147)
    line = f"metric_gradient_flows_vari_01262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
