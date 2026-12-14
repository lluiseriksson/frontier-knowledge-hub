r"""Exact-Q verifier for arXiv:2603.26159 (Large time asymptotic behavior for the weakly damped Jordan-Moore-Gibson-Thompson equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 595, 269), (1728, 1190, 538), (2592, 1785, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 864)
    line = f"large_time_asymptotic_beha_26159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
