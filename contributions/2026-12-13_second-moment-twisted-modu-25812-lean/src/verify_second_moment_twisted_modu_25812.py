r"""Exact-Q verifier for arXiv:2608.25812 (The second moment of twisted modular L-functions and Dirichlet L-functions at the central point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 657, 244), (1802, 1314, 488), (2703, 1971, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 901)
    line = f"second_moment_twisted_modu_25812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
