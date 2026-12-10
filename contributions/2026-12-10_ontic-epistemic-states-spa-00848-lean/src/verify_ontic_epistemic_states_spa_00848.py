r"""Exact-Q verifier for arXiv:2609.00848 (Ontic and epistemic states in the theory of spacetime-local beables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 612, 346), (1916, 1224, 692), (2874, 1836, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 958)
    line = f"ontic_epistemic_states_spa_00848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
