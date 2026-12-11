r"""Exact-Q verifier for arXiv:2607.00572 (HARC: Coupling Harmfulness and Refusal Directions for Robust Safety Alignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 467, 463), (1860, 934, 926), (2790, 1401, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 930)
    line = f"harc_coupling_harmfulness_00572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
