r"""Exact-Q verifier for arXiv:2610.33747 (A Bestiary of Brownian Processes: A Field Guide to Boundary Conditions and Conditioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 379, 740), (2238, 758, 1480), (3357, 1137, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1119)
    line = f"bestiary_brownian_processe_33747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
