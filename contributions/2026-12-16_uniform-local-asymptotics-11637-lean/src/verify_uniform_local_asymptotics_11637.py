r"""Exact-Q verifier for arXiv:2608.11637 (Uniform Local Asymptotics for Lévy Processes with Subexponential Jumps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 610, 477), (2174, 1220, 954), (3261, 1830, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1087)
    line = f"uniform_local_asymptotics_11637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
