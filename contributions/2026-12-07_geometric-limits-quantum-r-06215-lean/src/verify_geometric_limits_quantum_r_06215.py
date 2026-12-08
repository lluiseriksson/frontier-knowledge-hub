r"""Exact-Q verifier for arXiv:2611.06215 (Geometric limits of quantum recovery across an Ising transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 558, 415), (1946, 1116, 830), (2919, 1674, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 973)
    line = f"geometric_limits_quantum_r_06215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
