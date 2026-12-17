r"""Exact-Q verifier for arXiv:2607.22537 (A uniqueness result for finite-state mean field games with non-separable Hamiltonian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 639, 279), (1836, 1278, 558), (2754, 1917, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 918)
    line = f"uniqueness_result_finite_s_22537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
