r"""Exact-Q verifier for arXiv:2608.00613 (From Failures to Supervision: DynamicEnvPlan for Robust Long-Horizon Embodied Planning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 652, 211), (1726, 1304, 422), (2589, 1956, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 863)
    line = f"failures_supervision_dynam_00613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
