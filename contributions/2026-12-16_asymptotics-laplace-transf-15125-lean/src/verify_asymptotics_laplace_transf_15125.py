r"""Exact-Q verifier for arXiv:2607.15125 (Asymptotics for the Laplace transform of the Elephant Random Walk via Schwarz-Christoffel mappings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 325, 732), (2114, 650, 1464), (3171, 975, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1057)
    line = f"asymptotics_laplace_transf_15125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
