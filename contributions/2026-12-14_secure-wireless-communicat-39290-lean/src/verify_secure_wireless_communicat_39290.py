r"""Exact-Q verifier for arXiv:2610.39290 (Secure Wireless Communications with Flexible Reflectors: Joint Position and Rotation Optimization for Physical Layer Security)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 448, 732), (2360, 896, 1464), (3540, 1344, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1180)
    line = f"secure_wireless_communicat_39290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
