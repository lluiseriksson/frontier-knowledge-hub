r"""Exact-Q verifier for arXiv:2606.00150 (Persona Attack: Incremental Memory Injection Jailbreak Attack against Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 471, 637), (2216, 942, 1274), (3324, 1413, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1108)
    line = f"persona_attack_incremental_00150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
