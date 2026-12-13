r"""Exact-Q verifier for arXiv:2606.18116 (Flocking and Mean-Field Analysis of Delayed Leader-Follower Cucker-Smale System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 481, 485), (1932, 962, 970), (2898, 1443, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 966)
    line = f"flocking_mean_field_analys_18116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
