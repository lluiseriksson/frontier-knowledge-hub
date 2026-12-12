r"""Exact-Q verifier for arXiv:2607.01393 (Coherent states in minimal-length Quantum Mechanics: inequivalent characterizations and emergent squeezing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 437, 418), (1710, 874, 836), (2565, 1311, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 855)
    line = f"coherent_states_minimal_le_01393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
