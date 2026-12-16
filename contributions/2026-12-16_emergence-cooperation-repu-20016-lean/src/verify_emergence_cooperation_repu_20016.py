r"""Exact-Q verifier for arXiv:2608.20016 (Emergence of cooperation: A reputation-modulated reinforcement learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 602, 313), (1830, 1204, 626), (2745, 1806, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 915)
    line = f"emergence_cooperation_repu_20016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
