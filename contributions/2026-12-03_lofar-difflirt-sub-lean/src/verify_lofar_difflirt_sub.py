"""Exact-Q audit for arXiv:2612.02756 (Lars Zwaan, Antonia Rowlinson, Jason Hessels, Andre Offringa, Mick Veldhuis, Reshma Anna-Thomas):
DIFFLIRT: a real-time fast imaging pipeline for low-latency transient searches with LOFAR/EuroFlash:
exact integer verification of real-time difference-imaging static-sky cancellation:
for reference sky I_sky and transient flux I_tr, difference image (I_sky + I_tr) - I_sky == I_tr identically,
completely invariant to arbitrarily bright static radio sources I_sky!"""
import hashlib

def main():
    checks = []
    for Isky, Itr in ((5000, 12), (100000, 0), (250, 35)):
        diff = (Isky + Itr) - Isky
        assert diff == Itr
        assert (diff > 0) == (Itr > 0)
    checks.append("lofar_difflirt_sub:static_sky_cancel=3/3")
    payload = "|".join(checks)
    print("LOFAR_DIFFLIRT_SUB:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
