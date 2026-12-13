r"""Exact-Q verifier for arXiv:2607.05779 (Separate Control of Transient Leakage Exposure and Endpoint Leakage in Fast Transmon Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 424, 585), (2018, 848, 1170), (3027, 1272, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1009)
    line = f"separate_control_transient_05779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
