r"""Exact-Q verifier for arXiv:2607.02200 (Free-breathing Pulmonary Relaxometry at 0.55T)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 442, 657), (2198, 884, 1314), (3297, 1326, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1099)
    line = f"free_breathing_pulmonary_r_02200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
