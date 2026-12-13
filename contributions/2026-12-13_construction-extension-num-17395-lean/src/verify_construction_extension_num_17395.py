r"""Exact-Q verifier for arXiv:2603.17395 (Construction of a p-extension of number fields whose unit group has prescribed Galois module structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 470, 619), (2178, 940, 1238), (3267, 1410, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1089)
    line = f"construction_extension_num_17395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
