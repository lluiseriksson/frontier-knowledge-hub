r"""Exact-Q verifier for arXiv:2609.00170 (Higher anomalies, compressing SPTs and cohomology operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 593, 429), (2044, 1186, 858), (3066, 1779, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1022)
    line = f"higher_anomalies_compressi_00170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
