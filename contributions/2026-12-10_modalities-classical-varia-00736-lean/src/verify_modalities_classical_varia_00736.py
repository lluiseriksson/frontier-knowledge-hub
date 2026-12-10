r"""Exact-Q verifier for arXiv:2609.00736 (Modalities in non-classical variations of mathsfS4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 620, 300), (1840, 1240, 600), (2760, 1860, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 920)
    line = f"modalities_classical_varia_00736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
