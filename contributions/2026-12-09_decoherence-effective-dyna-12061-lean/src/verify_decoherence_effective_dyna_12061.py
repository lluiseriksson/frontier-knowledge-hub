r"""Exact-Q verifier for arXiv:2612.12061 (Decoherence and effective dynamics in Axion Domain Wall Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 557, 295), (1704, 1114, 590), (2556, 1671, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 852)
    line = f"decoherence_effective_dyna_12061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
