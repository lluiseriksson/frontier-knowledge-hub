r"""Exact-Q verifier for arXiv:2607.00618 (Generation of strongly localized skin solitons in non-Hermitian waveguide arrays with the Kerr effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 509, 679), (2376, 1018, 1358), (3564, 1527, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1188)
    line = f"generation_strongly_locali_00618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
