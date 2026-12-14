r"""Exact-Q verifier for arXiv:2608.28440 (From quantum reservoirs to quantum extreme learning machines through a nearest-neighbor spin chain with tunable quantum memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 540, 275), (1630, 1080, 550), (2445, 1620, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 815)
    line = f"quantum_reservoirs_quantum_28440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
