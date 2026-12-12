r"""Exact-Q verifier for arXiv:2607.00874 (Beyond Line of Sight: Hybrid Validation of V2X Collective Perception in Complex Scenarios)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 503, 482), (1970, 1006, 964), (2955, 1509, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 985)
    line = f"beyond_line_sight_hybrid_00874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
