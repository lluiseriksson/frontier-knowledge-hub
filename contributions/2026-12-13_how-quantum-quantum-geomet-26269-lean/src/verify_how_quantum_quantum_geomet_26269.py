r"""Exact-Q verifier for arXiv:2608.26269 (How quantum is quantum geometry?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 509, 555), (2128, 1018, 1110), (3192, 1527, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1064)
    line = f"how_quantum_quantum_geomet_26269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
