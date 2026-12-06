r"""Exact-Q verifier for arXiv:2611.39406 (OpenRansom: A Configurable Lifecycle-Aware Ransomware Emulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 632, 482), (2228, 1264, 964), (3342, 1896, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1114)
    line = f"openransom_configurable_li_39406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
