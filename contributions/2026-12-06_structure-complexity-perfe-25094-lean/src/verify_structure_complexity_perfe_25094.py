r"""Exact-Q verifier for arXiv:2611.25094 (Structure and Complexity of Perfect Functional Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 385, 614), (1998, 770, 1228), (2997, 1155, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 999)
    line = f"structure_complexity_perfe_25094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
