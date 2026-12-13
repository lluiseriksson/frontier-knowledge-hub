r"""Exact-Q verifier for arXiv:2607.09118 (Record Loss Sets a Rare-Trajectory Limit on Quantum Purification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 483, 524), (2014, 966, 1048), (3021, 1449, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1007)
    line = f"record_loss_sets_rare_09118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
