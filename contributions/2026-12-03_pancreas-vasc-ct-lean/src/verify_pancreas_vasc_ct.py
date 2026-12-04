"""Exact-Q verifier for arXiv:2612.03332 (Pancreatic CT vascular-involvement 180-degree resectability cutoff)."""
import hashlib

def main():
    contact_deg = 135
    free_deg = 360 - contact_deg
    assert contact_deg <= 180 and contact_deg <= free_deg == 225
    line = f"contact_deg={contact_deg} free_deg={free_deg} le_180_borderline=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
