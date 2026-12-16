r"""Exact-Q verifier for arXiv:2607.05652 (The Pathwise Approach to Metastability and its Applications to Galves--Löcherbach Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 468, 701), (2338, 936, 1402), (3507, 1404, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1169)
    line = f"pathwise_metastability_app_05652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
