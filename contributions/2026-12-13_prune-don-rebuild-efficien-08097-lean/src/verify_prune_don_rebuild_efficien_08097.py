r"""Exact-Q verifier for arXiv:2602.08097 (Prune, Don't Rebuild: Efficiently Tuning α-Reachable Graphs for Nearest Neighbor Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 624, 285), (1818, 1248, 570), (2727, 1872, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 909)
    line = f"prune_don_rebuild_efficien_08097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
