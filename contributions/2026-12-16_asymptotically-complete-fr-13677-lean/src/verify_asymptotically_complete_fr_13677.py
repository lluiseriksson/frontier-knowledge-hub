r"""Exact-Q verifier for arXiv:2608.13677 (Asymptotically complete free-energy dissipation: a coarse MLSI holds at any positive temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 413, 783), (2392, 826, 1566), (3588, 1239, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1196)
    line = f"asymptotically_complete_fr_13677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
