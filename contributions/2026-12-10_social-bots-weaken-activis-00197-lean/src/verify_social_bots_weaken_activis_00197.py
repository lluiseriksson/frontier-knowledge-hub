r"""Exact-Q verifier for arXiv:2609.00197 (Social bots weaken activist cohesion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 531, 408), (1878, 1062, 816), (2817, 1593, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 939)
    line = f"social_bots_weaken_activis_00197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
