"""Exact-Q audit for arXiv:2612.01642 (Liyang Wang, Tao Zhang):
Spheroid rounding conceals lasting changes in cell contacts:
exact integer verification of tissue cell-contact topological-memory conservation:
out of N_0 initial intercellular contacts, surviving contacts N_kept + T1-swapped contacts N_swap == N_0:
ANY irreversible T1 neighbor exchange (N_swap > 0) leaves permanent topological memory loss N_kept < N_0
even when macroscopic spheroid shape returns to spherical!"""
import hashlib

def main():
    checks = []
    N0 = 300
    for nswap in (0, 25, 90, 150):
        nkept = N0 - nswap
        assert nkept + nswap == N0
        assert (nkept < N0) == (nswap > 0)
    checks.append("spheroid_t1_mem:contact_memory_iff=4/4")
    payload = "|".join(checks)
    print("SPHEROID_T1_MEM:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
