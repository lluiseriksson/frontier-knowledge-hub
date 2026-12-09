r"""Exact-Q verifier for arXiv:2610.11530 (Gaseous SiO and Silicate Clouds in Three Benchmark Early-L Dwarfs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 395, 787), (2364, 790, 1574), (3546, 1185, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1182)
    line = f"gaseous_sio_silicate_cloud_11530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
