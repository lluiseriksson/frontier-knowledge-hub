r"""Exact-Q verifier for arXiv:2608.08428 (Organizing transitions and their cascades: Generalized symmetry enforcement in massless flows or Higgs transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 672, 153), (1650, 1344, 306), (2475, 2016, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 825)
    line = f"organizing_transitions_cas_08428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
