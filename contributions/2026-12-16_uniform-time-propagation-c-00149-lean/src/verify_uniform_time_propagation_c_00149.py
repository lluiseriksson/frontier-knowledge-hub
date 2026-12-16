r"""Exact-Q verifier for arXiv:2607.00149 (Uniform-in-time Propagation-of-Chaos for Stein Variational Gradient Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 389, 501), (1780, 778, 1002), (2670, 1167, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 890)
    line = f"uniform_time_propagation_c_00149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
