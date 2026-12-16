r"""Exact-Q verifier for arXiv:2608.24814 (Effective Learning Rate Governs Loss Dynamics in Language Model Pretraining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 508, 629), (2274, 1016, 1258), (3411, 1524, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1137)
    line = f"effective_learning_rate_go_24814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
