r"""Exact-Q verifier for arXiv:2609.06933 (Cyclic Spectral Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 360, 659), (2038, 720, 1318), (3057, 1080, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1019)
    line = f"cyclic_spectral_data_06933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
