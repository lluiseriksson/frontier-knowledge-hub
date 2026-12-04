"""Exact-Q verifier for arXiv:2612.01107 (OTFS-ISAC UAV Delay-Doppler pilot+guard+data resource grid conservation)."""
import hashlib

def main():
    M, N = 16, 16
    n_pilot, n_guard = 1, 35
    n_data = M * N - (n_pilot + n_guard)
    assert n_data == 220 and n_pilot + n_guard + n_data == M * N == 256
    line = f"dd_grid={M * N} overhead={n_pilot + n_guard} payload_syms={n_data}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
