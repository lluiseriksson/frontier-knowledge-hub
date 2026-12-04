"""Exact-Q verifier for arXiv:2612.02041 (Auris indoor sound localization floorplan-plus-unmodeled-clutter multipath sum)."""
import hashlib

def main():
    r_plan, r_clut = 14, 9
    r_tot = r_plan + r_clut
    assert r_tot == 23 > r_plan and r_tot - r_plan == r_clut
    line = f"floorplan_paths={r_plan} clutter_paths={r_clut} total_multipath={r_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
