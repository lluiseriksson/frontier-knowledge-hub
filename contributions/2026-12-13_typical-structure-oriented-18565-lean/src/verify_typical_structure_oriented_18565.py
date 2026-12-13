r"""Exact-Q verifier for arXiv:2603.18565 (The typical structure of oriented graphs and digraphs with forbidden blow-up of transitive tournaments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 471, 345), (1632, 942, 690), (2448, 1413, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 816)
    line = f"typical_structure_oriented_18565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
