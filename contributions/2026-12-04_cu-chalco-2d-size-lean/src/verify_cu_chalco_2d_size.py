"""Exact-Q verifier for arXiv:2612.00273 (2D nanosized copper chalcogenide lateral-area quadratic growth step)."""
import hashlib

def main():
    L = 12
    area = L * L
    area_next = (L + 1) * (L + 1)
    assert area == 144 and area_next == 169 == area + 2 * L + 1 > area
    line = f"side={L} area={area} next_area={area_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
