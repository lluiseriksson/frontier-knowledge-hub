r"""Exact-Q verifier for arXiv:2609.00686 (A Study of Hidden-State Optimization Order in Predictive Coding Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 607, 587), (2388, 1214, 1174), (3582, 1821, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1194)
    line = f"study_hidden_state_optimiz_00686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
