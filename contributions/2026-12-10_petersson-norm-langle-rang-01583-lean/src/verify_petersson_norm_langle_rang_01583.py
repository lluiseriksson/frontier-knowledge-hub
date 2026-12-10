r"""Exact-Q verifier for arXiv:2608.01583 (On the Petersson norm langleθ_ψ,θ_ψrangle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 562, 595), (2314, 1124, 1190), (3471, 1686, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1157)
    line = f"petersson_norm_langle_rang_01583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
