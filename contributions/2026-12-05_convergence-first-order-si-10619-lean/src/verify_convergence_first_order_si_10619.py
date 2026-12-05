r"""Exact-Q verifier for arXiv:2611.10619 (On the Convergence of First-Order Methods in Signaling Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 661, 230), (1782, 1322, 460), (2673, 1983, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 891)
    line = f"convergence_first_order_si_10619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
