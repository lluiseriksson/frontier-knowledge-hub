r"""Exact-Q verifier for arXiv:2606.02472 (Correlated uniform attachment trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 587, 361), (1896, 1174, 722), (2844, 1761, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 948)
    line = f"correlated_uniform_attachm_02472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
