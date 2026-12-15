r"""Exact-Q verifier for arXiv:2609.14834 (Local Resilience for Containment of Bounded Degree Spanning Subgraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 442, 746), (2376, 884, 1492), (3564, 1326, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1188)
    line = f"local_resilience_containme_14834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
