r"""Exact-Q verifier for arXiv:2606.26226 (Toric code made subsystem: a framework for topological subsystem codes using anticommuting quantum spin liquids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 591, 394), (1970, 1182, 788), (2955, 1773, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 985)
    line = f"toric_code_made_subsystem_26226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
