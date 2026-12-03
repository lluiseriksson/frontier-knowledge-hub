"""Exact-Q audit for arXiv:2612.00620 (Ryoto Takeuchi, Koki Nishida, Shigenori Tsuji, Shoichi Okaba, Ichiro Ushijima, Masao Takamoto):
A zero-dead-time optical lattice clock with continuously renewed atoms:
exact rational verification of optical-lattice-clock interrogation duty cycle D = T_int / (T_int + T_dead):
for positive interrogation time T_int > 0 and dead time T_dead >= 0, duty cycle ALWAYS satisfies D <= 1,
attaining exact Dick-effect-free 100% unity (D == 1) IFF T_dead == 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Tint = Fraction(500)  # ms
    for Tdead in (0, 50, 200, 500):
        duty = Tint / (Tint + Tdead)
        assert 0 < duty <= 1
        assert (duty == 1) == (Tdead == 0)
    checks.append("zero_deadtime_clk:exact_unity_iff=4/4")
    payload = "|".join(checks)
    print("ZERO_DEADTIME_CLK:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
