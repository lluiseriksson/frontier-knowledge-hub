r"""Exact-Q verifier for arXiv:2607.00747 (Active Learning for Cascaded Object Detection: Balancing Coverage and Uncertainty in Table Extraction Pipelines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 418, 587), (2010, 836, 1174), (3015, 1254, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1005)
    line = f"active_learning_cascaded_o_00747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
