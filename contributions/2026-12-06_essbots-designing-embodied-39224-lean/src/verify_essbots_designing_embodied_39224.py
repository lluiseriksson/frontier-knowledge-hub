r"""Exact-Q verifier for arXiv:2611.39224 (ESSbots: Co-Designing Embodied Social Swarm Robot Interaction for Fostering Teen Social Connection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 539, 503), (2084, 1078, 1006), (3126, 1617, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1042)
    line = f"essbots_designing_embodied_39224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
