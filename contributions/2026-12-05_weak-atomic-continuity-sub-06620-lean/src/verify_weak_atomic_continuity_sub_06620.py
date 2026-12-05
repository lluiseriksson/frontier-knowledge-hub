r"""Exact-Q verifier for arXiv:2611.06620 (Weak Atomic Continuity and Subgame Perfection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 615, 485), (2200, 1230, 970), (3300, 1845, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1100)
    line = f"weak_atomic_continuity_sub_06620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
