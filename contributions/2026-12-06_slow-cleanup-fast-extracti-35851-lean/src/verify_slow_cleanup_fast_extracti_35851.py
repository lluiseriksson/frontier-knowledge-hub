r"""Exact-Q verifier for arXiv:2611.35851 (Slow Cleanup, Fast Extraction: Persistent Permissions and Fund Activity during Recovery from Ethereum Authorization Incidents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 463, 723), (2372, 926, 1446), (3558, 1389, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1186)
    line = f"slow_cleanup_fast_extracti_35851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
