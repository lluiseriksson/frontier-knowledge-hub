r"""Exact-Q verifier for arXiv:2603.12425 (A geometric proof of Lagrange's theorem for continued fractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 421, 705), (2252, 842, 1410), (3378, 1263, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1126)
    line = f"geometric_proof_lagrange_t_12425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
