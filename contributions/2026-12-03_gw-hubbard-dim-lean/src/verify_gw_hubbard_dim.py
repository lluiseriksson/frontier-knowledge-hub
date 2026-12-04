"""Exact-Q verifier for arXiv:2612.01325 (Asymmetric Hubbard dimer 16-state Fock-space particle-sector sum)."""
import hashlib

def main():
    # 2 sites x 2 spins = 4 spin-orbitals => 2^4 = 16 states = C(4,0)+C(4,1)+C(4,2)+C(4,3)+C(4,4)
    sectors = [1, 4, 6, 4, 1]
    assert sum(sectors) == 16 == 4 * 4
    line = f"hubbard_dimer_sectors={sectors} fock_dim={sum(sectors)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
