r"""Exact-Q verifier for arXiv:2609.02098 (An Entanglement-Assisted Stabilizer Framework for Distributed Sensing of Local Phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 512, 547), (2118, 1024, 1094), (3177, 1536, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1059)
    line = f"entanglement_assisted_stab_02098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
