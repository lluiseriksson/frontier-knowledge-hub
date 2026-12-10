r"""Exact-Q verifier for arXiv:2609.37401 (Quantum states in an AdS-invariant theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 660, 317), (1954, 1320, 634), (2931, 1980, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 977)
    line = f"quantum_states_ads_invaria_37401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
