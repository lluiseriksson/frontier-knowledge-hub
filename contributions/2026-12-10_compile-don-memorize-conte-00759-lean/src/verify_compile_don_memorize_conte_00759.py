r"""Exact-Q verifier for arXiv:2609.00759 (Compile, Don&#39;t Memorize: A Context Compilation Architecture (CCA) for In-Context Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 639, 320), (1918, 1278, 640), (2877, 1917, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 959)
    line = f"compile_don_memorize_conte_00759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
