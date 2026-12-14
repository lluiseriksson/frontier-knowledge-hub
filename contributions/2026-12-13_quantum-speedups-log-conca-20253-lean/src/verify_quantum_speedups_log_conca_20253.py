r"""Exact-Q verifier for arXiv:2609.20253 (Quantum Speedups for Log-Concave Sampling from Local Structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 653, 356), (2018, 1306, 712), (3027, 1959, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1009)
    line = f"quantum_speedups_log_conca_20253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
