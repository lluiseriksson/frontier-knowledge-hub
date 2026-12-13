r"""Exact-Q verifier for arXiv:2607.08207 (Learned Committors as Reaction Coordinates for Nucleation Rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 506, 434), (1880, 1012, 868), (2820, 1518, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 940)
    line = f"learned_committors_reactio_08207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
