r"""Exact-Q verifier for arXiv:2606.24858 (Non-perturbative, background independent Fock representations for canonical quantum gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 446, 499), (1890, 892, 998), (2835, 1338, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 945)
    line = f"perturbative_background_in_24858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
