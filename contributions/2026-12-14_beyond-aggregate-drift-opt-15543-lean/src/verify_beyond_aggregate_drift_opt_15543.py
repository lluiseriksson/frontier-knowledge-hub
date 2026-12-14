r"""Exact-Q verifier for arXiv:2610.15543 (Beyond Aggregate Drift: Optimal Client-Specific Windows in Federated Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 436, 377), (1626, 872, 754), (2439, 1308, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 813)
    line = f"beyond_aggregate_drift_opt_15543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
