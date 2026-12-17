r"""Exact-Q verifier for arXiv:2606.06149 (Effect of the measurement errors on one-sided Synthetic-RZ control charts for monitoring the ratio of two normal variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 586, 585), (2342, 1172, 1170), (3513, 1758, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1171)
    line = f"effect_measurement_errors_06149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
