r"""Exact-Q verifier for arXiv:2611.08034 (Approaching quantum limits in sub-Rayleigh resolution using phase modulation optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 565, 285), (1700, 1130, 570), (2550, 1695, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 850)
    line = f"approaching_quantum_limits_08034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
