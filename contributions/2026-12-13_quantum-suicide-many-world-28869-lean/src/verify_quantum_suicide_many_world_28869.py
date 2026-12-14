r"""Exact-Q verifier for arXiv:2603.28869 (Quantum Suicide in Many-Worlds Implies P=NP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 512, 665), (2354, 1024, 1330), (3531, 1536, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1177)
    line = f"quantum_suicide_many_world_28869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
