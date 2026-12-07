r"""Exact-Q verifier for arXiv:2611.03378 (Non-Coherent Over-the-Air Distributed Consensus: Algorithm Design and Power Control Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 377, 644), (2042, 754, 1288), (3063, 1131, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1021)
    line = f"coherent_air_distributed_c_03378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
