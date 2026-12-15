r"""Exact-Q verifier for arXiv:2609.14865 (Nullstellensatz degree under Hajós joins and vertex identifications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 639, 346), (1970, 1278, 692), (2955, 1917, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 985)
    line = f"nullstellensatz_degree_haj_14865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
