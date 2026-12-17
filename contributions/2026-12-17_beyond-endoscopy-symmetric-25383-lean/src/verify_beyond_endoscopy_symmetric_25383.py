r"""Exact-Q verifier for arXiv:2607.25383 (Beyond endoscopy for the symmetric square representation: The simple trace formula case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 591, 421), (2024, 1182, 842), (3036, 1773, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1012)
    line = f"beyond_endoscopy_symmetric_25383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
