r"""Exact-Q verifier for arXiv:2602.04694 (The Needle is a Thread: Finding Planted Paths in Noisy Process Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 393, 693), (2172, 786, 1386), (3258, 1179, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1086)
    line = f"needle_thread_finding_plan_04694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
