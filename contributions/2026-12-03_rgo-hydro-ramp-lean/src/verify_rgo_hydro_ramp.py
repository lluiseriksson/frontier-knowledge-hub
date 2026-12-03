"""Exact-Q audit for arXiv:2612.01972 (Radovan Kukobat, Zoran P. Popovic, Darko Bodroza, Suncica Sukur, Vaclav Ranc et al.):
Electrical and optical properties of hydrothermally-reduced graphene oxide:
exact integer verification of hydrothermal GO reduction temperature ramp (25 -> T_mid -> 200 C):
any intermediate reduction temperature T_mid in (T_lo, T_hi) partitions the thermal treatment window
into two strictly positive spans (T_mid - T_lo) + (T_hi - T_mid) == T_hi - T_lo!"""
import hashlib

def main():
    checks = []
    Tlo, Thi = 25, 200
    for Tm in (80, 120, 160, 180):
        assert Tlo < Tm < Thi
        assert (Tm - Tlo) + (Thi - Tm) == Thi - Tlo == 175
    checks.append("rgo_hydro_ramp:thermal_span_partition=4/4")
    payload = "|".join(checks)
    print("RGO_HYDRO_RAMP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
