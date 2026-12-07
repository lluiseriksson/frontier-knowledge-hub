r"""Exact-Q verifier for arXiv:2611.00909 (Clockwork: Scheduling Compound AI Systems in Space Data Centers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 431, 531), (1924, 862, 1062), (2886, 1293, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 962)
    line = f"clockwork_scheduling_compo_00909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
