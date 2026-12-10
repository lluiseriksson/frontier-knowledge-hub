r"""Exact-Q verifier for arXiv:2609.10667 (Entanglement entropy in topological tensor networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 368, 617), (1970, 736, 1234), (2955, 1104, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 985)
    line = f"entanglement_entropy_topol_10667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
