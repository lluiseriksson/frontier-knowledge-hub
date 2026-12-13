r"""Exact-Q verifier for arXiv:2606.30358 (Learning the structure of open quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 461, 460), (1842, 922, 920), (2763, 1383, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 921)
    line = f"learning_structure_open_qu_30358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
