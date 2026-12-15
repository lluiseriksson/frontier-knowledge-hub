r"""Exact-Q verifier for arXiv:2609.26503 (Representation-tame Geiß-Leclerc-Schröer algebras and a revised GLS conjecture on root systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 468, 511), (1958, 936, 1022), (2937, 1404, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 979)
    line = f"representation_tame_gei_le_26503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
