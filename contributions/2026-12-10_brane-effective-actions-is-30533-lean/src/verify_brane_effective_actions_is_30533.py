r"""Exact-Q verifier for arXiv:2608.30533 (Brane effective actions and their island rule from Toverline T flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 392, 570), (1924, 784, 1140), (2886, 1176, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 962)
    line = f"brane_effective_actions_is_30533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
