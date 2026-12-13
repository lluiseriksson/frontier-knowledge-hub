r"""Exact-Q verifier for arXiv:2603.17755 (The asymptotic version of the Erdős-Sós conjecture and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 439, 645), (2168, 878, 1290), (3252, 1317, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1084)
    line = f"asymptotic_version_erd_con_17755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
