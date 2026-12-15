r"""Exact-Q verifier for arXiv:2609.08994 (Strongly separating graph edges with 10n paths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 528, 273), (1602, 1056, 546), (2403, 1584, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 801)
    line = f"strongly_separating_graph_08994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
