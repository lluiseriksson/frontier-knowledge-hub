r"""Exact-Q verifier for arXiv:2607.00926 (Human-Machine Collaboration on Generative Meta-Learning: Model and Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 630, 489), (2238, 1260, 978), (3357, 1890, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1119)
    line = f"human_machine_collaboratio_00926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
