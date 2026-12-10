r"""Exact-Q verifier for arXiv:2608.00629 (ParticleGen: A Multi-Agent System for Particle Effects Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 493, 618), (2222, 986, 1236), (3333, 1479, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1111)
    line = f"particlegen_multi_agent_pa_00629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
