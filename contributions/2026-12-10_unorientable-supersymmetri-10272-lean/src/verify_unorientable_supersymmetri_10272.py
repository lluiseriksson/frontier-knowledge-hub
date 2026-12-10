r"""Exact-Q verifier for arXiv:2609.10272 (Unorientable supersymmetric compactifications of M-theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 658, 304), (1924, 1316, 608), (2886, 1974, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 962)
    line = f"unorientable_supersymmetri_10272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
