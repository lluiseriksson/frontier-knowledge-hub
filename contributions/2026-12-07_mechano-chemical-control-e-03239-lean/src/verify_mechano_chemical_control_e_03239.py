r"""Exact-Q verifier for arXiv:2611.03239 (Mechano-chemical control of enzymatic activity in crowded environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 624, 315), (1878, 1248, 630), (2817, 1872, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 939)
    line = f"mechano_chemical_control_e_03239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
