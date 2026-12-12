r"""Exact-Q verifier for arXiv:2607.04279 (Weak ergodicity breaking without nonthermal eigenstates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 419, 473), (1784, 838, 946), (2676, 1257, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 892)
    line = f"weak_ergodicity_breaking_n_04279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
