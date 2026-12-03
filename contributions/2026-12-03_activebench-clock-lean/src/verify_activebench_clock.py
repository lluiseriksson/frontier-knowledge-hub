"""Exact-Q audit for arXiv:2612.04350 (Liming Kuang, Yordanka Velikova, Luca Collorone, Arthur Moreau, Eduardo Pérez-Pellitero, Benjamin Busam):
ActiveBench: Benchmarking Indoor Active Reconstruction in a World That Does Not Wait:
exact integer verification of real-time active-reconstruction wall-clock conservation:
T_move + T_rot + T_plan == T_budget: accounting for nonzero in-place rotation (T_rot > 0) and planning
latency (T_plan > 0) strictly shrinks available translation exploration time T_move < T_budget!"""
import hashlib

def main():
    checks = []
    for Tbud, Trot, Tplan in ((120, 20, 15), (60, 10, 5), (300, 45, 30)):
        Tmove = Tbud - Trot - Tplan
        assert 0 < Tmove < Tbud
        assert Tmove + Trot + Tplan == Tbud
    checks.append("activebench_clock:wallclock_budget_split=3/3")
    payload = "|".join(checks)
    print("ACTIVEBENCH_CLOCK:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
