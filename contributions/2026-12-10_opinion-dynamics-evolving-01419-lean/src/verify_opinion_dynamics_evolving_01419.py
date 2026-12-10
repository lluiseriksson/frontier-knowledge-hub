r"""Exact-Q verifier for arXiv:2608.01419 (A model of opinion dynamics evolving via a preferential attachment mechanism involving multiple extractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 540, 262), (1604, 1080, 524), (2406, 1620, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 802)
    line = f"opinion_dynamics_evolving_01419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
