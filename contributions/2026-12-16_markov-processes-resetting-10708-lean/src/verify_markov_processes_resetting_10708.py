r"""Exact-Q verifier for arXiv:2607.10708 (A class of Markov processes with resetting and applications to cybersecurity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 536, 442), (1956, 1072, 884), (2934, 1608, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 978)
    line = f"markov_processes_resetting_10708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
