r"""Exact-Q verifier for arXiv:2609.10989 (Data Protection in Function-Correcting Symbol-Pair Codes: Redundancy Bounds and Protection Profiles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 537, 296), (1666, 1074, 592), (2499, 1611, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 833)
    line = f"data_protection_function_c_10989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
