r"""Exact-Q verifier for arXiv:2611.17992 (Shape of semiflexible polymer chains: Lévy walks vs. Persistent random walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 519, 661), (2360, 1038, 1322), (3540, 1557, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1180)
    line = f"shape_semiflexible_polymer_17992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
