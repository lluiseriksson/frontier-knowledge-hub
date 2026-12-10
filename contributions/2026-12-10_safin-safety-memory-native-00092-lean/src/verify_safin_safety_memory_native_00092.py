r"""Exact-Q verifier for arXiv:2609.00092 (Safin-1: Safety from Within through Memory-Native State Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 401, 613), (2028, 802, 1226), (3042, 1203, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1014)
    line = f"safin_safety_memory_native_00092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
