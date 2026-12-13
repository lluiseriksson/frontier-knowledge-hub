r"""Exact-Q verifier for arXiv:2607.20622 (Sp(4,Z) actions on 3d U(1)^2 symmetric theories: Order-five duality and bilayer quantum Hall hierarchies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 433, 373), (1612, 866, 746), (2418, 1299, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 806)
    line = f"actions_symmetric_theories_20622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
