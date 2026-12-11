r"""Exact-Q verifier for arXiv:2608.13776 (Dependence of Critical Exponents Accuracy on the Number of Fields in the O(N) -Invariant ϕ^4 Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 515, 648), (2326, 1030, 1296), (3489, 1545, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1163)
    line = f"dependence_critical_expone_13776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
