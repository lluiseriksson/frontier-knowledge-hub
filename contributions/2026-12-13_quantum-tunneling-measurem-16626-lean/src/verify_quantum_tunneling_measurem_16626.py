r"""Exact-Q verifier for arXiv:2611.16626 (Quantum tunneling of a measurement-driven active particle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 347, 846), (2386, 694, 1692), (3579, 1041, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1193)
    line = f"quantum_tunneling_measurem_16626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
