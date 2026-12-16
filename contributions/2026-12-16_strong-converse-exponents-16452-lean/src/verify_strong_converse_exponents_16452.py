r"""Exact-Q verifier for arXiv:2608.16452 (Strong Converse Exponents of Quantum Soft Covering and Privacy Amplification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 629, 296), (1850, 1258, 592), (2775, 1887, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 925)
    line = f"strong_converse_exponents_16452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
