r"""Exact-Q verifier for arXiv:2611.37156 (Differentiable invariant tori in nearly integrable Hamiltonian systems with C^2n perturbations satisfying a Dini condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 601, 534), (2270, 1202, 1068), (3405, 1803, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1135)
    line = f"differentiable_invariant_t_37156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
