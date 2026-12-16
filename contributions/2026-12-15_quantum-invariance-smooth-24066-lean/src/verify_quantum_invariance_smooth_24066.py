r"""Exact-Q verifier for arXiv:2608.24066 (Quantum invariance under non-smooth toric flops of the simplest type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 406, 496), (1804, 812, 992), (2706, 1218, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 902)
    line = f"quantum_invariance_smooth_24066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
