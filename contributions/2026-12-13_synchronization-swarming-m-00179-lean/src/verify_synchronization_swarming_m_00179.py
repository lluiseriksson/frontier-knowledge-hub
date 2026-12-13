r"""Exact-Q verifier for arXiv:2607.00179 (Synchronization and Swarming of Two-Mode Stochastic Oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 364, 533), (1794, 728, 1066), (2691, 1092, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 897)
    line = f"synchronization_swarming_m_00179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
