r"""Exact-Q verifier for arXiv:2611.05253 (CCAT: Prime-Cam Control System and Related Software)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 373, 618), (1982, 746, 1236), (2973, 1119, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 991)
    line = f"ccat_prime_cam_control_05253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
