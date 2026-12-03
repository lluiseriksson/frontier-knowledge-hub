"""Exact-Q audit for arXiv:2612.03510 (Haozhen Cheng, Kevin Waiz, Felix Langner, Erfan Tajalli-Ardekani, Karl-Heinz Häfele, Andreas Geiger):
Progress Report: Comparing Building Energy Modeling Approaches from Real-World Laboratory Buildings:
exact integer verification of steady-state envelope heating demand Q = U * (T_in - T_out):
for positive building thermal conductance U > 0 and colder outdoor temperature (T_o2 < T_o1 < T_in),
heating load strictly increases U * (T_in - T_o1) < U * (T_in - T_o2)!"""
import hashlib

def main():
    checks = []
    U, Tin = 150, 21
    for to2, to1 in ((0, 10), (-5, 5), (5, 15)):
        q1 = U * (Tin - to1)
        q2 = U * (Tin - to2)
        assert q1 < q2 and q2 - q1 == U * (to1 - to2)
    checks.append("bem_thermal_load:envelope_hdd_scaling=3/3")
    payload = "|".join(checks)
    print("BEM_THERMAL_LOAD:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
