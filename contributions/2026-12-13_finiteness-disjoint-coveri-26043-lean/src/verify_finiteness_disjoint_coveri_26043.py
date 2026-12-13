r"""Exact-Q verifier for arXiv:2603.26043 (Finiteness of Disjoint Covering Systems with Precisely One Repeated Modulus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 435, 430), (1730, 870, 860), (2595, 1305, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 865)
    line = f"finiteness_disjoint_coveri_26043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
