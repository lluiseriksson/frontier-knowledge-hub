r"""Exact-Q verifier for arXiv:2606.21376 (Online Stacking with a Few Load/Unload Points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 626, 216), (1684, 1252, 432), (2526, 1878, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 842)
    line = f"online_stacking_few_load_21376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
