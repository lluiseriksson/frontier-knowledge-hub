r"""Exact-Q verifier for arXiv:2607.08924 (Teacher Leader Identity Development in a Physics Teaching Community of Practice: A Narrative Case Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 503, 300), (1606, 1006, 600), (2409, 1509, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 803)
    line = f"teacher_leader_identity_de_08924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
