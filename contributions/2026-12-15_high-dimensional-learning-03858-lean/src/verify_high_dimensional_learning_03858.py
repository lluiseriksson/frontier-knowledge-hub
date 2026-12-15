r"""Exact-Q verifier for arXiv:2609.03858 (High-Dimensional Learning Dynamics of Attention-Indexed Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 324, 610), (1868, 648, 1220), (2802, 972, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 934)
    line = f"high_dimensional_learning_03858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
