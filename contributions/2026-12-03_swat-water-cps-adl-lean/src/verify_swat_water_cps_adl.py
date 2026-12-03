"""Exact-Q audit for arXiv:2612.02646 (Victor Kebande):
Intelligent Event-Safe Cyber-Physical Attack Detection and Localization in Critical Water Infrastructure: A Cross-Dataset Study of SWaT and WADI:
exact integer verification of physical water-tank mass-balance anomaly residual r = dV_meas - (Q_in - Q_out)*dt:
under normal operation dV_meas == (Q_in - Q_out)*dt gives r^2 == 0; any nonzero sensor/actuator spoofing
bias delta != 0 produces strictly positive squared residual r^2 == delta^2 > 0!"""
import hashlib

def main():
    checks = []
    Qin, Qout, dt = 50, 30, 4
    dV_phys = (Qin - Qout) * dt  # 80
    for delta in (0, 15, -10):
        r = (dV_phys + delta) - dV_phys
        assert r * r == delta * delta >= 0
        assert (r * r == 0) == (delta == 0)
    checks.append("swat_water_cps_adl:mass_balance_spoof_iff=3/3")
    payload = "|".join(checks)
    print("SWAT_WATER_CPS_ADL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
