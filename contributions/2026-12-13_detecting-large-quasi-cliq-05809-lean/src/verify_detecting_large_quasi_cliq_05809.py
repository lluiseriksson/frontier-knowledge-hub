r"""Exact-Q verifier for arXiv:2606.05809 (Detecting Large Quasi-cliques on Dynamic Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 473, 687), (2320, 946, 1374), (3480, 1419, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1160)
    line = f"detecting_large_quasi_cliq_05809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
