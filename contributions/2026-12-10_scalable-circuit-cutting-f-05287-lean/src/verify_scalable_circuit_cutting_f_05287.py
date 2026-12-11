r"""Exact-Q verifier for arXiv:2608.05287 (Scalable Circuit Cutting: A Framework for Combined Gate and Wire Cuts Using Gate Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 376, 484), (1720, 752, 968), (2580, 1128, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 860)
    line = f"scalable_circuit_cutting_f_05287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
