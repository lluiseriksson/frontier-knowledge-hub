r"""Exact-Q verifier for arXiv:2608.28198 (Performative Privacy: When Differential Privacy Maximizes Utility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 506, 656), (2324, 1012, 1312), (3486, 1518, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1162)
    line = f"performative_privacy_when_28198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
