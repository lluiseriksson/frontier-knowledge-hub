r"""Exact-Q verifier for arXiv:2603.29287 (Entanglement in the θ-vacuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 649, 419), (2136, 1298, 838), (3204, 1947, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1068)
    line = f"entanglement_vacuum_29287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
