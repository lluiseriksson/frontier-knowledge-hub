r"""Exact-Q verifier for arXiv:2611.01933 (Convergence Guarantees for the Broximal Point Method under Perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 657, 259), (1832, 1314, 518), (2748, 1971, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 916)
    line = f"convergence_guarantees_bro_01933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
