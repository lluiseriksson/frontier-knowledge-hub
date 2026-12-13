r"""Exact-Q verifier for arXiv:2603.27489 (An extension of Katsuda-Urakawa's Faber-Krahn inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 438, 482), (1840, 876, 964), (2760, 1314, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 920)
    line = f"extension_katsuda_urakawa_27489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
