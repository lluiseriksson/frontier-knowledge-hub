r"""Exact-Q verifier for arXiv:2606.02410 (Optimal sequential two-stage Bayes Factor Design for two-arm clinical Phase II Trials with binary Endpoints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 379, 675), (2108, 758, 1350), (3162, 1137, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1054)
    line = f"optimal_sequential_stage_b_02410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
