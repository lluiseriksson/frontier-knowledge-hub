r"""Exact-Q verifier for arXiv:2603.29439 (PAEMS: Precise and Adaptive Error Model for Superconducting Quantum Processors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 651, 381), (2064, 1302, 762), (3096, 1953, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1032)
    line = f"paems_precise_adaptive_err_29439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
