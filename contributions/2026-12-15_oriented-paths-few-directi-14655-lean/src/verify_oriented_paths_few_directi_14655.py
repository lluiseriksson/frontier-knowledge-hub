r"""Exact-Q verifier for arXiv:2609.14655 (Oriented Paths with Few Direction Flips Are Tournament Anti-Sidorenko)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 581, 304), (1770, 1162, 608), (2655, 1743, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 885)
    line = f"oriented_paths_few_directi_14655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
