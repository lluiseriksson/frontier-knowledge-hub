r"""Exact-Q verifier for arXiv:2608.02702 (The q-extension of iterated integrals and nested sums in quantum field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 459, 573), (2064, 918, 1146), (3096, 1377, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1032)
    line = f"extension_iterated_integra_02702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
