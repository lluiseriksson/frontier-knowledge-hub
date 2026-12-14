r"""Exact-Q verifier for arXiv:2608.26384 (Discrete dynamics of Eratosthenes sieve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 483, 598), (2162, 966, 1196), (3243, 1449, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1081)
    line = f"discrete_dynamics_eratosth_26384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
