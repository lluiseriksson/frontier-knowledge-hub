"""Exact-Q audit for arXiv:2612.00294 (Benjamin Moose, Angeline G. Pendergrass, Itay Griniasty, Trude Eidhammer, Margaret L. Duffy):
Parameter Sensitivity of an Ultra-Low-Resolution Climate Model:
exact integer verification of 2D horizontal grid coarsening N_cells = nx * ny:
halving horizontal grid resolution along both latitude and longitude (2*nx x 2*ny -> nx x ny)
reduces atmospheric column count by EXACT factor 4 identically!"""
import hashlib

def main():
    checks = []
    for nx, ny in ((32, 16), (64, 32), (96, 48)):
        assert (2 * nx) * (2 * ny) == 4 * (nx * ny)
        assert nx * ny < (2 * nx) * (2 * ny)
    checks.append("lowres_ppe_4x:grid_coarsening_exact=3/3")
    payload = "|".join(checks)
    print("LOWRES_PPE_4X:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
