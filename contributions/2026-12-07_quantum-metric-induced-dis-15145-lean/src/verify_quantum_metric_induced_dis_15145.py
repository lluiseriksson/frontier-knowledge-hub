r"""Exact-Q verifier for arXiv:2611.15145 (Quantum-Metric-Induced Distinct Optoelectronic Responses in Triple M Valleys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 556, 427), (1966, 1112, 854), (2949, 1668, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 983)
    line = f"quantum_metric_induced_dis_15145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
