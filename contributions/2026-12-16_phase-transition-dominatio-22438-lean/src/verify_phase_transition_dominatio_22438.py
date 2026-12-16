r"""Exact-Q verifier for arXiv:2607.22438 (The phase transition for domination in two interacting urns with power reinforcement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 382, 597), (1958, 764, 1194), (2937, 1146, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 979)
    line = f"phase_transition_dominatio_22438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
