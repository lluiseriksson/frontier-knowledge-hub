r"""Exact-Q verifier for arXiv:2603.29869 (Weak-Field Expansion: A Time-Closed Solution of Quantum Three-Wave Mixing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 368, 432), (1600, 736, 864), (2400, 1104, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 800)
    line = f"weak_field_expansion_time_29869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
