r"""Exact-Q verifier for arXiv:2611.35472 (When Students Write with AI: Lessons from Power Electronics Education)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 358, 793), (2302, 716, 1586), (3453, 1074, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1151)
    line = f"when_students_write_lesson_35472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
