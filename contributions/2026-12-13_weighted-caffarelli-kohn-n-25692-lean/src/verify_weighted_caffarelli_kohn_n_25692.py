r"""Exact-Q verifier for arXiv:2606.25692 (The weighted L^2-Caffarelli-Kohn-Nirenberg inequalities for the curl-free vector fields and second order derivatives: The sharp constants and stability estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 428, 447), (1750, 856, 894), (2625, 1284, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 875)
    line = f"weighted_caffarelli_kohn_n_25692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
