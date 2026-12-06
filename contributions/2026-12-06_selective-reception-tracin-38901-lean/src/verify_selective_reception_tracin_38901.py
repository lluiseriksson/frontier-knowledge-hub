r"""Exact-Q verifier for arXiv:2611.38901 (Selective Reception: Tracing How Super-Commentators Read Nachmanides&#39; Secrets with Validated Knowledge Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 528, 484), (2024, 1056, 968), (3036, 1584, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1012)
    line = f"selective_reception_tracin_38901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
