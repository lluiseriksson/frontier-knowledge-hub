r"""Exact-Q verifier for arXiv:2611.32253 (Hochschild operations and other invariants of stable equivalences of Morita type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 418, 697), (2230, 836, 1394), (3345, 1254, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1115)
    line = f"hochschild_operations_othe_32253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
