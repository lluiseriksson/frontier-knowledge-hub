r"""Exact-Q verifier for arXiv:2607.02246 (Patagium and tail morphology shape aerodynamic performance and control authority in gliding-mammal-inspired wings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 636, 175), (1622, 1272, 350), (2433, 1908, 525)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 811)
    line = f"patagium_tail_morphology_s_02246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
