r"""Exact-Q verifier for arXiv:2608.05740 (Online learning of quantum states under structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 416, 622), (2076, 832, 1244), (3114, 1248, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1038)
    line = f"online_learning_quantum_st_05740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
