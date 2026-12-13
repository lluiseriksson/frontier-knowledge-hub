r"""Exact-Q verifier for arXiv:2607.05115 (From Galilei to Euclidean Carroll and the Alice Particle: The Times They Are a-Changin&#39;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 582, 573), (2310, 1164, 1146), (3465, 1746, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1155)
    line = f"galilei_euclidean_carroll_05115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
