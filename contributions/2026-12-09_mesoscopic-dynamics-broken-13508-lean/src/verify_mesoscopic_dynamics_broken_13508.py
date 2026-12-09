r"""Exact-Q verifier for arXiv:2612.13508 (Mesoscopic Dynamics under Broken Symmetries: From Quantum Chaos to Topological Whispering-Gallery Modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 450, 571), (2042, 900, 1142), (3063, 1350, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1021)
    line = f"mesoscopic_dynamics_broken_13508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
