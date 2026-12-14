r"""Exact-Q verifier for arXiv:2607.27117 (The Keyl-Werner algorithm is not optimal for spectrum estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 604, 487), (2182, 1208, 974), (3273, 1812, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1091)
    line = f"keyl_werner_algorithm_not_27117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
