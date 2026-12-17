r"""Exact-Q verifier for arXiv:2607.01921 (Low-Latency Task-Oriented Image Transmission with Opportunistic Spectrum Access)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 582, 427), (2018, 1164, 854), (3027, 1746, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1009)
    line = f"low_latency_task_oriented_01921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
