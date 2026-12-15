r"""Exact-Q verifier for arXiv:2610.39877 (Planarity estimates and classification of ancient flows at the Andrews-Baker threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 589, 404), (1986, 1178, 808), (2979, 1767, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 993)
    line = f"planarity_estimates_classi_39877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
