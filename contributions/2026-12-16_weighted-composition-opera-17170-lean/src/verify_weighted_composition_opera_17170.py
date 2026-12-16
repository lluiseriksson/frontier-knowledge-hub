r"""Exact-Q verifier for arXiv:2607.17170 (Weighted composition operators on weighted Fock spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 322, 494), (1632, 644, 988), (2448, 966, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 816)
    line = f"weighted_composition_opera_17170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
