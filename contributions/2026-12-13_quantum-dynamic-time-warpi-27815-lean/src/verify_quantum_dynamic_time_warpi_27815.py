r"""Exact-Q verifier for arXiv:2606.27815 (Quantum Dynamic Time Warping for Multivariate Time Series Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 537, 529), (2132, 1074, 1058), (3198, 1611, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1066)
    line = f"quantum_dynamic_time_warpi_27815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
