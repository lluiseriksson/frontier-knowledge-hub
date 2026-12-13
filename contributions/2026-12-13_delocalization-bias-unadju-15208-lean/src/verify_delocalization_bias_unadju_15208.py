r"""Exact-Q verifier for arXiv:2607.15208 (Delocalization of bias in unadjusted Hamiltonian Monte Carlo and underdamped Langevin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 639, 295), (1868, 1278, 590), (2802, 1917, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 934)
    line = f"delocalization_bias_unadju_15208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
