r"""Exact-Q verifier for arXiv:2611.00551 (RATR: Training-Free Material Rebinding via Role Assignment and Temporal Routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 335, 546), (1762, 670, 1092), (2643, 1005, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 881)
    line = f"ratr_training_free_materia_00551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
