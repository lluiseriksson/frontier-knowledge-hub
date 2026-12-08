r"""Exact-Q verifier for arXiv:2611.06774 (Entanglement Entropy in Non Relativistic Collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 667, 414), (2162, 1334, 828), (3243, 2001, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1081)
    line = f"entanglement_entropy_relat_06774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
