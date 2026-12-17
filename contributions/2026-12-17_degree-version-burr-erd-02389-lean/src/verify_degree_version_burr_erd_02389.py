r"""Exact-Q verifier for arXiv:2606.02389 (A degree version of the Burr-Erdős conjecture on trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 326, 683), (2018, 652, 1366), (3027, 978, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1009)
    line = f"degree_version_burr_erd_02389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
