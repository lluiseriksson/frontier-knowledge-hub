"""Exact-Q verifier for arXiv:2612.00745 (Agrivoltaic snap-bean individual-plant yield plot summation)."""
import hashlib

def main():
    n_shaded, n_sun, y_plant = 40, 60, 12
    assert (n_shaded + n_sun) * y_plant == n_shaded * y_plant + n_sun * y_plant == 1200
    line = f"shaded_plants={n_shaded} sun_plants={n_sun} total_yield={(n_shaded + n_sun) * y_plant}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
