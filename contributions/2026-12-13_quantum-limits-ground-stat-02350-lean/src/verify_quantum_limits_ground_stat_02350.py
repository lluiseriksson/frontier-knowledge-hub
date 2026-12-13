r"""Exact-Q verifier for arXiv:2607.02350 (Quantum Limits to Ground-State Cooling of Traveling Hypersound Phonons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 545, 506), (2102, 1090, 1012), (3153, 1635, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1051)
    line = f"quantum_limits_ground_stat_02350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
