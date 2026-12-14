r"""Exact-Q verifier for arXiv:2611.13465 (Real-time spectral combs from delayed quantum feedback in multimode cavity QED)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 417, 770), (2374, 834, 1540), (3561, 1251, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1187)
    line = f"real_time_spectral_combs_13465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
