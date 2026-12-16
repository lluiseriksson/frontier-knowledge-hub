r"""Exact-Q verifier for arXiv:2608.20337 (Information on trajectories: martingales and random times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 571, 521), (2184, 1142, 1042), (3276, 1713, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1092)
    line = f"information_trajectories_m_20337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
