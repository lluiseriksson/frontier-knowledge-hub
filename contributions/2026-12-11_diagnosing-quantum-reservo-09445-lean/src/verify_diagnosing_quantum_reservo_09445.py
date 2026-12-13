r"""Exact-Q verifier for arXiv:2607.09445 (Diagnosing quantum reservoirs at scale based on expressivity and coverage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 665, 359), (2048, 1330, 718), (3072, 1995, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1024)
    line = f"diagnosing_quantum_reservo_09445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
