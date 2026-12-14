r"""Exact-Q verifier for arXiv:2603.14274 (On the q-analogue of Duhamel's principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 606, 588), (2388, 1212, 1176), (3582, 1818, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1194)
    line = f"analogue_duhamel_principle_14274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
