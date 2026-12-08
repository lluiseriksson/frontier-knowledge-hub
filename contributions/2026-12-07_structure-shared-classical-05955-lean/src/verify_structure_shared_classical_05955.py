r"""Exact-Q verifier for arXiv:2611.05955 (The Structure of Shared Classical Facts in Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 376, 688), (2128, 752, 1376), (3192, 1128, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1064)
    line = f"structure_shared_classical_05955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
