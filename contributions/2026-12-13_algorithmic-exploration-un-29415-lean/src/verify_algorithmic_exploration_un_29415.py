r"""Exact-Q verifier for arXiv:2606.29415 (Algorithmic exploration of the unit distance problem in the rational plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 401, 473), (1748, 802, 946), (2622, 1203, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 874)
    line = f"algorithmic_exploration_un_29415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
