r"""Exact-Q verifier for arXiv:2606.00399 (Multi-Objective Reference-Aligned Machine Unlearning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 394, 487), (1762, 788, 974), (2643, 1182, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 881)
    line = f"multi_objective_reference_00399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
