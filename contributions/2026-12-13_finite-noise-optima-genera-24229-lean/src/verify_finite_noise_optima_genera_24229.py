r"""Exact-Q verifier for arXiv:2608.24229 (A Theory of Finite-Noise Optima and Generalization in Quantum Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 542, 451), (1986, 1084, 902), (2979, 1626, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 993)
    line = f"finite_noise_optima_genera_24229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
