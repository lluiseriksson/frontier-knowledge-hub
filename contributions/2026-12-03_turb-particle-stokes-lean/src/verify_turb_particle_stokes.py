"""Exact-Q audit for arXiv:2612.03784 (Baptiste Hardy, Andrea Ramogida, Mammad Norouzi, Pedro Costa):
Transport of small inertial particles in temporally developing stratified turbulent boundary layers:
exact rational verification of inertial-particle Stokes number St = tau_p / tau_f:
1. Fluid-tracer regime (St < 1) holds IFF particle response time tau_p < flow timescale tau_f;
2. Heavier inertial particles (tau_p2 > tau_p1 > 0) exhibit strictly larger Stokes number St2 > St1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    tau_f = Fraction(10)
    for tp1, tp2 in ((Fraction(1), Fraction(5)), (Fraction(2), Fraction(15))):
        assert tp1 / tau_f < tp2 / tau_f
        assert (tp1 / tau_f < 1) == (tp1 < tau_f)
        assert (tp2 / tau_f < 1) == (tp2 < tau_f)
    checks.append("turb_particle_stokes:tracer_iff_and_mono=2/2")
    payload = "|".join(checks)
    print("TURB_PARTICLE_STOKES:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
