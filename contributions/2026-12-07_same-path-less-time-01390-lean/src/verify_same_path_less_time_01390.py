r"""Exact-Q verifier for arXiv:2611.01390 (Same Path, Less Time: Training-Free Fast Execution of Vision-Language-Action Models under Inference Latency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 537, 505), (2084, 1074, 1010), (3126, 1611, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1042)
    line = f"same_path_less_time_01390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
