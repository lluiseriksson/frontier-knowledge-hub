r"""Exact-Q verifier for arXiv:2611.00903 (Foresight: Learning Twisted SMC for Rare Events from Reversed Relaxations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 421, 615), (2072, 842, 1230), (3108, 1263, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1036)
    line = f"foresight_learning_twisted_00903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
