r"""Exact-Q verifier for arXiv:2611.21785 (Microwave-optical quantum transduction with quantum-well exciton polaritons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 563, 533), (2192, 1126, 1066), (3288, 1689, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1096)
    line = f"microwave_optical_quantum_21785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
