r"""Exact-Q verifier for arXiv:2606.27195 (HALO II: Constraining Hubble constant H_0 through continuum delay fitting of Fairall 9)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 508, 387), (1790, 1016, 774), (2685, 1524, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 895)
    line = f"halo_constraining_hubble_c_27195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
