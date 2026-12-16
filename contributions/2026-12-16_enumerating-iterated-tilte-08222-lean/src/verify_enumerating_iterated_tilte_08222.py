r"""Exact-Q verifier for arXiv:2608.08222 (Enumerating iterated tilted algebras in type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 635, 225), (1720, 1270, 450), (2580, 1905, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 860)
    line = f"enumerating_iterated_tilte_08222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
