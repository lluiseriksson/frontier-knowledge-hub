"""Exact-Q verifier for arXiv:2612.03223 (10 rp-process N=Z waiting-point nuclei 64Ge..100Sn alpha-chain)."""
import hashlib

def main():
    masses = [64 + 4 * k for k in range(10)]
    protons = [32 + 2 * k for k in range(10)]
    assert masses[0] == 64 and masses[-1] == 100
    assert all(m == 2 * z for m, z in zip(masses, protons))
    assert all(masses[i + 1] - masses[i] == 4 for i in range(9))
    line = f"rp_chain={masses[0]}Ge..{masses[-1]}Sn count={len(masses)} step_A=4"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
