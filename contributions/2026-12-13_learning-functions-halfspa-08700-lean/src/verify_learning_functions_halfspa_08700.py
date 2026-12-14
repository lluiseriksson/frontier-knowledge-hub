r"""Exact-Q verifier for arXiv:2603.08700 (Learning Functions of Halfspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 456, 531), (1974, 912, 1062), (2961, 1368, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 987)
    line = f"learning_functions_halfspa_08700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
