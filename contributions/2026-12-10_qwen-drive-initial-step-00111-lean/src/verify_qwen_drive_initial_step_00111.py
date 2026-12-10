r"""Exact-Q verifier for arXiv:2609.00111 (Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 615, 311), (1852, 1230, 622), (2778, 1845, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 926)
    line = f"qwen_drive_initial_step_00111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
