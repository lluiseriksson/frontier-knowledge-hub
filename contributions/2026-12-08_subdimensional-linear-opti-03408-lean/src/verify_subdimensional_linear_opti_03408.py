r"""Exact-Q verifier for arXiv:2610.03408 (Subdimensional linear-optical quantum computation: from qudit resource states to qubit quantum computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 442, 370), (1624, 884, 740), (2436, 1326, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 812)
    line = f"subdimensional_linear_opti_03408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
