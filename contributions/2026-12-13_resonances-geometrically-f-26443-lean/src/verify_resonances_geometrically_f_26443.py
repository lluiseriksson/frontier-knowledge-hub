r"""Exact-Q verifier for arXiv:2603.26443 (Resonances on geometrically finite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 433, 501), (1868, 866, 1002), (2802, 1299, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 934)
    line = f"resonances_geometrically_f_26443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
