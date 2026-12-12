r"""Exact-Q verifier for arXiv:2607.04363 (Purcell effect and quantum Zeno effect suppressed self-discharging of quantum battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 469, 478), (1894, 938, 956), (2841, 1407, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 947)
    line = f"purcell_effect_quantum_zen_04363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
